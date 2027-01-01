#!/usr/bin/env python3
"""Exp3 (Board task 153): within-stratum delta-AUC, answer-only, compat vs vuln.
Post hoc, labelled new. 0 GPU. Locked keys read locally, never written out.
Strata: Exp17-19 k x hops; Exp15/16 hops only. Exp16 CCC vs VVV.
Within AUC per skin = pair-count-weighted average of stratum AUCs.
Bootstrap: paired graph resampling stratified by design cell x label, B=10000.
Pooling: inverse-variance across experiments (bootstrap SEs), normal 95% CI.
"""
import json, math, os
from collections import defaultdict
import numpy as np
from statistics import NormalDist

N = NormalDist()
BASE = os.path.expanduser("~/workspace/daughter-research/experiments/")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "auc_robustness.json")
B, SEED = 10000, 20261231

EXPS = {
 "exp15": ("experiment_15_isomorphic_renaming", ["results/exp15_trackB/predictions.jsonl"],
           lambda k: k["skin"] in ("compatibility", "vulnerability"),
           lambda k: "compat" if k["skin"] == "compatibility" else "vuln",
           lambda k: (k["hops"],)),
 "exp16": ("experiment_16_semantic_ablation", ["results/exp16_trackB/predictions.jsonl"],
           lambda k: k["arm"] in ("CCC", "VVV"),
           lambda k: "compat" if k["arm"] == "CCC" else "vuln",
           lambda k: (k["hops"],)),
 "exp17": ("experiment_17_evidence_strength", ["results/exp17_trackB/predictions.jsonl"],
           lambda k: k["instruction"] == "answer_only" and k["skin"] in ("compatibility", "vulnerability"),
           lambda k: "compat" if k["skin"] == "compatibility" else "vuln",
           lambda k: (k["k"], k["hops"])),
 "exp18": ("experiment_18_v2_connected",
           ["results/kaggle_v2_2026-12-30/experiment_18_structured_enumeration/results/exp18_test_trackB/predictions.jsonl"],
           lambda k: k["instruction"] == "answer_only" and k["skin"] in ("compatibility", "vulnerability"),
           lambda k: "compat" if k["skin"] == "compatibility" else "vuln",
           lambda k: (k["k"], k["hops"])),
 "exp19": ("experiment_19_v2_dismantling",
           ["results/kaggle_v2_2026-12-30/experiment_19_dismantling/results/exp19_stage1_exp19_A0_answer_only/predictions.jsonl"],
           lambda k: k["skin"] in ("compatibility", "vulnerability"),
           lambda k: "compat" if k["skin"] == "compatibility" else "vuln",
           lambda k: (k["k"], k["hops"])),
}

def load(exp):
    path, pred_files, keep, skin_of, cell_of = EXPS[exp]
    key = {}
    for l in open(BASE + path + "/dataset/key_labels.locked.jsonl"):
        r = json.loads(l); key[r["task_id"]] = r
    rows = []
    for pf in pred_files:
        for l in open(BASE + path + "/" + pf):
            p = json.loads(l); k = key.get(p["task_id"])
            if k is None or not keep(k):
                continue
            rows.append({"graph_id": k["graph_id"], "label": 1 if k["label"] == "YES" else 0,
                         "skin": skin_of(k), "cell": cell_of(k), "p": p.get("p_yes_binary")})
    return rows

def auc_pairs(pos, neg):
    """Return (auc, n_pairs, tied_pairs) for score arrays."""
    if len(pos) == 0 or len(neg) == 0:
        return None, 0, 0
    cmp = (pos[:, None] > neg[None, :]).astype(float) + 0.5 * (pos[:, None] == neg[None, :])
    tied = int((pos[:, None] == neg[None, :]).sum())
    return float(cmp.mean()), len(pos) * len(neg), tied

def zroc_slope(scores, labels):
    """OLS slope of z(H) on z(F) over unique-score thresholds, log-linear correction."""
    pos = scores[labels == 1]; neg = scores[labels == 0]
    if len(pos) < 5 or len(neg) < 5:
        return None
    thr = np.unique(np.quantile(scores, np.linspace(0.02, 0.98, 49)))
    H = np.array([((pos >= t).sum() + 0.5) / (len(pos) + 1) for t in thr])
    F = np.array([((neg >= t).sum() + 0.5) / (len(neg) + 1) for t in thr])
    zH = np.array([N.inv_cdf(min(max(h, 1e-6), 1 - 1e-6)) for h in H])
    zF = np.array([N.inv_cdf(min(max(f, 1e-6), 1 - 1e-6)) for f in F])
    if np.std(zF) == 0:
        return None
    return float(np.polyfit(zF, zH, 1)[0])

results = {}
rng_master = np.random.default_rng(SEED)
for exp in EXPS:
    rows = load(exp)
    missing = defaultdict(int)
    for r in rows:
        if r["p"] is None:
            missing[f"{r['cell']}|{r['skin']}"] += 1
    rows = [r for r in rows if r["p"] is not None]
    graphs = sorted({r["graph_id"] for r in rows})
    gidx = {g: i for i, g in enumerate(graphs)}
    # per graph: cell, label (fixed across skins, verified separately)
    gmeta = {}
    for r in rows:
        gmeta[r["graph_id"]] = (r["cell"], r["label"])
    cells = sorted({r["cell"] for r in rows})
    # point estimates
    per_skin = {}
    for skin in ("compat", "vuln"):
        sr = [r for r in rows if r["skin"] == skin]
        pos = np.array([r["p"] for r in sr if r["label"] == 1])
        neg = np.array([r["p"] for r in sr if r["label"] == 0])
        pooled_auc, pooled_pairs, tied = auc_pairs(pos, neg)
        wsum, psum, stratum = 0.0, 0, {}
        for c in cells:
            cp = np.array([r["p"] for r in sr if r["cell"] == c and r["label"] == 1])
            cn = np.array([r["p"] for r in sr if r["cell"] == c and r["label"] == 0])
            a, npairs, _ = auc_pairs(cp, cn)
            stratum[str(c)] = {"auc": a, "pairs": npairs, "n_pos": len(cp), "n_neg": len(cn)}
            if a is not None:
                wsum += a * npairs; psum += npairs
        per_skin[skin] = {"pooled_auc": pooled_auc, "within_auc": wsum / psum,
                          "tied_pair_share": tied / pooled_pairs if pooled_pairs else None,
                          "n": len(sr), "strata": stratum,
                          "zroc_slope": zroc_slope(np.array([r["p"] for r in sr]),
                                                   np.array([r["label"] for r in sr]))}
    delta_within = per_skin["compat"]["within_auc"] - per_skin["vuln"]["within_auc"]
    delta_pooled = per_skin["compat"]["pooled_auc"] - per_skin["vuln"]["pooled_auc"]

    # stratified paired graph bootstrap: weights per graph
    strata_graphs = defaultdict(list)
    for g in graphs:
        strata_graphs[gmeta[g]].append(gidx[g])
    rng = np.random.default_rng(rng_master.integers(0, 2**31))
    W = np.zeros((B, len(graphs)))
    for idxs in strata_graphs.values():
        idxs = np.array(idxs)
        draws = rng.choice(idxs, size=(B, len(idxs)), replace=True)
        for b in range(B):
            np.add.at(W[b], draws[b], 1.0)
    # bootstrap within AUC per skin via pair matrices per cell
    boot_delta = np.zeros(B)
    boot_zroc = {s: [] for s in ("compat", "vuln")}
    for skin, sign in (("compat", 1.0), ("vuln", -1.0)):
        sr = [r for r in rows if r["skin"] == skin]
        num = np.zeros(B); den = np.zeros(B)
        for c in cells:
            cp = [r for r in sr if r["cell"] == c and r["label"] == 1]
            cn = [r for r in sr if r["cell"] == c and r["label"] == 0]
            if not cp or not cn:
                continue
            A = (np.array([r["p"] for r in cp])[:, None] > np.array([r["p"] for r in cn])[None, :]).astype(float) \
                + 0.5 * (np.array([r["p"] for r in cp])[:, None] == np.array([r["p"] for r in cn])[None, :])
            U = W[:, [gidx[r["graph_id"]] for r in cp]]
            V = W[:, [gidx[r["graph_id"]] for r in cn]]
            num += np.einsum("bi,ij,bj->b", U, A, V)
            den += U.sum(1) * V.sum(1)
        boot_delta += sign * (num / den)
        # z-ROC slope bootstrap on first 2000 resamples (graph-weighted via expansion cap)
        score_of = {r["graph_id"]: r["p"] for r in sr}
        for b in range(2000):
            w = W[b].astype(int)
            gs = [graphs[i] for i in range(len(graphs)) if w[i] > 0]
            sc = np.repeat([score_of[g] for g in gs], [w[gidx[g]] for g in gs])
            lb = np.repeat([gmeta[g][1] for g in gs], [w[gidx[g]] for g in gs])
            s = zroc_slope(sc, lb)
            if s is not None:
                boot_zroc[skin].append(s)
    se = float(boot_delta.std(ddof=1))
    ci = [float(np.quantile(boot_delta, 0.025)), float(np.quantile(boot_delta, 0.975))]
    z = delta_within / se if se else None
    p_two = 2 * (1 - N.cdf(abs(z))) if z is not None else None
    for skin in ("compat", "vuln"):
        bs = sorted(boot_zroc[skin])
        per_skin[skin]["zroc_slope_ci95"] = [bs[int(0.025 * len(bs))], bs[int(0.975 * len(bs)) - 1]] if bs else None
        c = per_skin[skin]["zroc_slope_ci95"]
        per_skin[skin]["zroc_wholly_outside_0.75_1.25"] = bool(c and (c[1] < 0.75 or c[0] > 1.25))
    results[exp] = {"n_rows": len(rows), "n_graphs": len(graphs), "cells": [str(c) for c in cells],
                    "per_skin": per_skin, "delta_within": delta_within, "delta_pooled": delta_pooled,
                    "pooled_minus_within_shift": delta_pooled - delta_within,
                    "boot_se": se, "boot_ci95": ci, "z": z, "p_two_sided": p_two,
                    "missing_scores_by_cell_skin": dict(missing),
                    "missing_total": int(sum(missing.values()))}
    print(exp, "delta_within", round(delta_within, 4), "se", round(se, 4), "shift",
          round(delta_pooled - delta_within, 4), flush=True)

def iv_pool(exps):
    ds = np.array([results[e]["delta_within"] for e in exps])
    ses = np.array([results[e]["boot_se"] for e in exps])
    w = 1.0 / ses**2
    mu = float((w * ds).sum() / w.sum()); se = float(math.sqrt(1.0 / w.sum()))
    Q = float((w * (ds - mu)**2).sum())
    return {"experiments": exps, "pooled_delta": mu, "se": se,
            "ci95": [mu - 1.96 * se, mu + 1.96 * se], "Q": Q, "Q_df": len(exps) - 1,
            "weights": {e: float(wi / w.sum()) for e, wi in zip(exps, w)}}

all_exps = list(EXPS)
pool = iv_pool(all_exps)
pool_wo = iv_pool([e for e in all_exps if e not in ("exp15", "exp17")])
loo = {e: iv_pool([x for x in all_exps if x != e])["pooled_delta"] for e in all_exps}
# Holm across 5 experiments
order = sorted(all_exps, key=lambda e: results[e]["p_two_sided"])
holm, running = {}, 0.0
for i, e in enumerate(order):
    running = max(running, (len(order) - i) * results[e]["p_two_sided"])
    holm[e] = min(1.0, running)
verdict_pass = pool["ci95"][0] > 0 and all(v > 0 for v in loo.values())
out = {"task": 153, "label": "post hoc, new analysis; frozen Exp15-19 classifications unchanged",
       "bootstrap": {"B": B, "seed": SEED, "unit": "graph, paired across skins, stratified by design cell x label"},
       "per_experiment": results, "iv_pool_all": pool, "iv_pool_without_exp15_exp17": pool_wo,
       "leave_one_out_pooled": loo, "holm_p": holm,
       "verdict": "PASS" if verdict_pass else "FAIL",
       "wording": ("criterion-dominant, with a small discrimination advantage for compatibility in this model"
                   if verdict_pass else "criterion-dominant; discrimination difference unresolved")}
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps({"pool": pool, "pool_wo": pool_wo, "loo": loo, "holm": holm,
                  "verdict": out["verdict"]}, indent=1))
