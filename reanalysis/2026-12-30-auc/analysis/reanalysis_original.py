#!/usr/bin/env python3
"""Daughter reanalysis: discrimination vs YES-tendency. CPU only, existing raw only.
Metrics per group + graph-clustered bootstrap contrasts. Logits (p_yes_binary) exist
in all prediction files, so ROC AUC and SDT criterion are computable."""
import json, math, os, random
from collections import defaultdict
from statistics import NormalDist

BASE = os.path.expanduser("~/workspace/daughter-research/experiments/")
OUT = os.path.expanduser("~/workspace/daughter-reanalysis-2026-12-30/reanalysis.json")
N = NormalDist()

EXPS = {
 "exp15": ("experiment_15_isomorphic_renaming", ["results/exp15_trackB/predictions.jsonl"], ["skin"]),
 "exp16": ("experiment_16_semantic_ablation", ["results/exp16_trackB/predictions.jsonl"], ["arm"]),
 "exp17": ("experiment_17_evidence_strength", ["results/exp17_trackB/predictions.jsonl"], ["instruction","skin"]),
 "exp18": ("experiment_18_v2_connected",
           ["results/kaggle_v2_2026-12-30/experiment_18_structured_enumeration/results/exp18_test_trackB/predictions.jsonl"],
           ["instruction","skin"]),
 "exp19": ("experiment_19_v2_dismantling",
           [f"results/kaggle_v2_2026-12-30/experiment_19_dismantling/results/exp19_stage1_exp19_{a}/predictions.jsonl"
            for a in ["A0_answer_only","A1_full_scaffold","A2_sham_enum"]],
           ["instruction","skin"]),
}

def load(exp):
    path, pred_files, group_keys = EXPS[exp]
    key = {json.loads(l)["task_id"]: json.loads(l)
           for l in open(BASE+path+"/dataset/key_labels.locked.jsonl")}
    rows = []
    for pf in pred_files:
        for l in open(BASE+path+"/"+pf):
            p = json.loads(l); k = key.get(p["task_id"])
            if k is None: continue
            rows.append({
                "task_id": p["task_id"], "graph_id": k["graph_id"],
                "label": 1 if k["label"]=="YES" else 0,
                "pred": 1 if p["prediction"]=="YES" else 0,
                "p_yes": p.get("p_yes_binary"),
                "parse_failure": bool(p.get("parse_failure")),
                **{g: k.get(g) for g in group_keys},
            })
    return rows, group_keys

def auc(rows):
    pos = [r["p_yes"] for r in rows if r["label"]==1 and r["p_yes"] is not None]
    neg = [r["p_yes"] for r in rows if r["label"]==0 and r["p_yes"] is not None]
    if not pos or not neg: return None
    neg_sorted = sorted(neg)
    import bisect
    score = 0.0
    for x in pos:
        lo = bisect.bisect_left(neg_sorted, x); hi = bisect.bisect_right(neg_sorted, x)
        score += lo + 0.5*(hi-lo)
    return score/(len(pos)*len(neg))

def metrics(rows):
    n=len(rows); tp=sum(r["pred"]==1 and r["label"]==1 for r in rows)
    fp=sum(r["pred"]==1 and r["label"]==0 for r in rows)
    tn=sum(r["pred"]==0 and r["label"]==0 for r in rows)
    fn=sum(r["pred"]==0 and r["label"]==1 for r in rows)
    sens = tp/(tp+fn) if tp+fn else None      # YES recall
    spec = tn/(tn+fp) if tn+fp else None      # NO recall
    ba = (sens+spec)/2 if sens is not None and spec is not None else None
    # SDT with log-linear correction
    h=(tp+0.5)/(tp+fn+1); f=(fp+0.5)/(fp+tn+1)
    dprime = N.inv_cdf(h)-N.inv_cdf(f)
    criterion = -0.5*(N.inv_cdf(h)+N.inv_cdf(f))  # >0 = NO-tendency, <0 = YES-tendency
    return {
        "n":n,"tp":tp,"fp":fp,"tn":tn,"fn":fn,
        "yes_rate":(tp+fp)/n, "base_rate_yes":(tp+fn)/n,
        "accuracy":(tp+tn)/n, "balanced_accuracy":ba,
        "youden_j":(sens+spec-1) if ba is not None else None,
        "sens_yes_recall":sens,"spec_no_recall":spec,
        "precision_yes":tp/(tp+fp) if tp+fp else None,
        "precision_no":tn/(tn+fn) if tn+fn else None,
        "auc":auc(rows),"dprime":dprime,"criterion_c":criterion,
        "mean_p_yes":(lambda vs: sum(vs)/len(vs) if vs else None)([r["p_yes"] for r in rows if r["p_yes"] is not None]),
        "n_missing_p_yes":sum(r["p_yes"] is None for r in rows),
        "parse_failures":sum(r["parse_failure"] for r in rows),
    }

def group_rows(rows, keys):
    g=defaultdict(list)
    for r in rows: g[tuple(str(r[k]) for k in keys)].append(r)
    return g

# ---- clustered bootstrap over graphs ----
def boot_contrasts(rows, specs, B=500, seed=20261230):
    """specs: name -> fn(rows_subset_selector) where selector(group_dict)->value or None.
    Resample graph_ids with replacement; all rows of sampled graphs included (with multiplicity)."""
    by_graph=defaultdict(list)
    for r in rows: by_graph[r["graph_id"]].append(r)
    graphs=list(by_graph)
    rng=random.Random(seed)
    samples={name:[] for name in specs}
    for _ in range(B):
        sampled=[]
        for _ in graphs:
            sampled.extend(by_graph[rng.choice(graphs)])
        for name,fn in specs.items():
            v=fn(sampled)
            if v is not None: samples[name].append(v)
    out={}
    for name,vals in samples.items():
        vals.sort()
        if vals:
            out[name]={"ci95":[vals[int(0.025*len(vals))], vals[int(0.975*len(vals))-1]],
                       "n_boot":len(vals),
                       "frac_le_0":sum(v<=0 for v in vals)/len(vals)}
    return out

def sel(rows, **kw):
    return [r for r in rows if all(str(r[k])==v for k,v in kw.items())]

def diff(rows, a_kw, b_kw, metric):
    a,b=sel(rows,**a_kw),sel(rows,**b_kw)
    if not a or not b: return None
    ma,mb=metrics(a)[metric],metrics(b)[metric]
    return None if ma is None or mb is None else ma-mb

results={}
for exp in EXPS:
    rows, keys = load(exp)
    groups = group_rows(rows, keys)
    results[exp] = {
        "n_rows": len(rows), "n_graphs": len({r['graph_id'] for r in rows}),
        "group_keys": keys,
        "groups": {"|".join(k): metrics(v) for k,v in sorted(groups.items())},
        "pooled": metrics(rows),
    }
    print(exp, len(rows), "rows,", results[exp]["n_graphs"], "graphs")

# ---- key contrasts ----
contrasts={}
# Exp15: skin gaps (compat - vuln) in accuracy vs BA vs AUC vs criterion
rows,_=load("exp15")
specs={}
for m in ["accuracy","balanced_accuracy","auc","criterion_c","yes_rate"]:
    specs[f"exp15_compat_minus_vuln_{m}"]=(lambda m: lambda rs: diff(rs,{"skin":"compatibility"},{"skin":"vulnerability"},m))(m)
    specs[f"exp15_neutral_minus_vuln_{m}"]=(lambda m: lambda rs: diff(rs,{"skin":"neutral"},{"skin":"vulnerability"},m))(m)
contrasts["exp15"]={"point":{n:f(rows) for n,f in specs.items()}, **{}}
contrasts["exp15"]["boot"]=boot_contrasts(rows,specs)

# Exp16: VVV vs CCC (full vuln vs full compat wording)
rows,_=load("exp16"); specs={}
for m in ["accuracy","balanced_accuracy","auc","criterion_c","yes_rate"]:
    specs[f"exp16_CCC_minus_VVV_{m}"]=(lambda m: lambda rs: diff(rs,{"arm":"CCC"},{"arm":"VVV"},m))(m)
contrasts["exp16"]={"point":{n:f(rows) for n,f in specs.items()},"boot":boot_contrasts(rows,specs)}

# Exp17/18: instruction effect within skin + skin gap within instruction
for exp,ins_a,ins_b in [("exp17","enumerate","answer_only"),("exp18","structured_enum","answer_only")]:
    rows,_=load(exp); specs={}
    for skin in ["vulnerability","compatibility","neutral"]:
        for m in ["accuracy","balanced_accuracy","auc","criterion_c","yes_rate"]:
            specs[f"{exp}_{ins_a}_minus_{ins_b}_{skin}_{m}"]=(lambda s,m: lambda rs: diff(rs,{"instruction":ins_a,"skin":s},{"instruction":ins_b,"skin":s},m))(skin,m)
    for ins in [ins_a,ins_b]:
        for m in ["accuracy","balanced_accuracy","auc","criterion_c"]:
            specs[f"{exp}_compat_minus_vuln_{ins}_{m}"]=(lambda i,m: lambda rs: diff(rs,{"instruction":i,"skin":"compatibility"},{"instruction":i,"skin":"vulnerability"},m))(ins,m)
    contrasts[exp]={"point":{n:f(rows) for n,f in specs.items()},"boot":boot_contrasts(rows,specs)}

# Exp19: A1 vs A2, A1 vs A0, skin gaps per arm
rows,_=load("exp19"); specs={}
for a,b in [("A1_full_scaffold","A2_sham_enum"),("A1_full_scaffold","A0_answer_only"),("A2_sham_enum","A0_answer_only")]:
    for m in ["accuracy","balanced_accuracy","auc","criterion_c","yes_rate"]:
        specs[f"exp19_{a}_minus_{b}_pooled_{m}"]=(lambda a,b,m: lambda rs: diff(rs,{"instruction":a},{"instruction":b},m))(a,b,m)
        for skin in ["vulnerability","compatibility","neutral"]:
            specs[f"exp19_{a}_minus_{b}_{skin}_{m}"]=(lambda a,b,s,m: lambda rs: diff(rs,{"instruction":a,"skin":s},{"instruction":b,"skin":s},m))(a,b,skin,m)
for arm in ["A0_answer_only","A1_full_scaffold","A2_sham_enum"]:
    for m in ["accuracy","balanced_accuracy","auc","criterion_c","yes_rate"]:
        specs[f"exp19_compat_minus_vuln_{arm}_{m}"]=(lambda a,m: lambda rs: diff(rs,{"instruction":a,"skin":"compatibility"},{"instruction":a,"skin":"vulnerability"},m))(arm,m)
contrasts["exp19"]={"point":{n:f(rows) for n,f in specs.items()},"boot":boot_contrasts(rows,specs)}

results["contrasts"]=contrasts
with open(OUT,"w") as f: json.dump(results,f,indent=1)
print("wrote",OUT)
