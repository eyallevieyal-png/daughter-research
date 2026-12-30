# Experiment 15 — Isomorphic Renaming: Results

Offline analysis with the frozen `exp15/analysis.py` (sha256 `70943e1c…`, matches manifest).
Blinded dataset hash `62b8e9c4…` and key/labels hash `cf32d6f8…` re-verified before analysis.
Run: Kaggle Tesla T4, Qwen2.5-7B-Instruct revision `a09a3545…`, NF4, greedy, Track B early-stop.
2,304/2,304 predictions, 576/576 graphs complete in all 4 arms, 0 parse failures.
Headline numbers recomputed independently from raw predictions + locked key; exact agreement.

## Per-skin (n=576 each, YES/NO 288/288)

| Skin | Accuracy | YES recall | NO recall | B = YES−NO recall (pp) | Pred YES rate |
|---|---|---|---|---|---|
| vulnerability | 52.9% | 9.4% (27/288) | 96.5% (278/288) | −87.2 | 6.4% |
| access | 59.5% | 26.7% (77/288) | 92.4% (266/288) | −65.6 | 17.2% |
| neutral | 59.9% | 46.2% (133/288) | 73.6% (212/288) | −27.4 | 36.3% |
| compatibility | 63.4% | 68.1% (196/288) | 58.7% (169/288) | +9.4 | 54.7% |

Median latency ~1.23–1.30 s/task in every skin.

## Primary contrasts (paired cluster bootstrap over graphs, 10,000 reps, Holm over P1–P3)

| Contrast | Estimate | 95% CI | Holm p |
|---|---|---|---|
| P1 = B_vuln − B_comp | −96.5 pp | [−104.5, −88.5] | <0.001 (0.0 in bootstrap) |
| P2 = B_neutral | −27.4 pp | [−35.1, −20.1] | <0.001 |
| P3 = B_access − B_comp | −75.0 pp | [−83.7, −66.3] | <0.001 |

Materiality threshold ≥20 pp and equivalence margin ±15 pp, both preregistered.
P1 is material and significant; B_neutral is material, significant, and not equivalent to 0.

## Classification: H3 — interaction

Per the frozen decision rules: a large semantic skin effect (P1 −96.5 pp on identical
graphs) coexists with a residual NO bias under neutral renaming (P2 −27.4 pp).
Neither pure semantic prior (H1, requires neutral ≈ 0) nor pure structural bias
(H2, requires P1 ≈ 0) fits; H4 (no reproduction) is rejected — the Exp14 family
effect reproduces and is larger under within-graph pairing.

Interpretation limits: neutral renaming also changes the task to abstract
reachability, so the residual −27.4 pp may partly reflect abstraction difficulty,
as preregistered. The skin-swap contrast P1 is the clean causal estimate:
identical logic, evidence, labels and fact order; only semantic skin differs,
and YES recall moves from 9.4% (vulnerability) to 68.1% (compatibility).

Raw outputs: `results/exp15_trackB/predictions.jsonl`, `results/analysis.json`.
The Exp15 set is now seen; do not tune on it. Multi-agent/routing remain NO-GO.
