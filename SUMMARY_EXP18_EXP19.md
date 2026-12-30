# Exp18 + Exp19 — Combined Summary (2026-12-30)

Question: a large skin-dependent decision bias (answer-only gap
~+85-95pp between isomorphic skins) — does structured enumeration
remove it, and is the active ingredient the enumeration format or the
connected scaffold?

## Exp18 v2 — PASS, INTEGRATION-DOMINANT + STRENGTH-UNRESOLVED

Qwen2.5-7B, 2,592 rows, raw reconciliation exact, M1-M5 PASS.
Gate +88.43pp; delta_struct +91.67pp MATERIAL; residual structured gap
-3.24pp NEGLIGIBLE; delta_strength -10.42pp UNRESOLVED. Limitation: no
sham arm, so format vs connectivity could not be separated; exact
chain-set only ~31-38%; residual fidelity gap remained.

## Exp19 v2 Stage 1 — PASS, INTEGRATION-CONNECTIVITY +
## FIDELITY-GAP-PERSISTS + STRENGTH-UNRESOLVED

Fresh graphs, zero overlap with earlier sets. 432 graphs × 3 skins ×
3 arms (A0 answer-only, A1 full connected scaffold, A2 sham enumeration
matched for format/length without connectivity or verdict forcing)
= 3,888 rows, 0 parse failures, independent raw audit exact.

| Estimand | Estimate | Verdict |
|---|---:|---|
| Gate D_A0 | +84.26pp [74.54, 93.98] | PASS |
| P1 Δ_sham = D_A2 − D_A1 | +61.11pp [48.61, 74.07] | MATERIAL |
| P2 residual D_A1 | +3.70pp, 90% CI [−1.85, 9.26] | NEGLIGIBLE |
| D_A2 (sham) | +64.81pp | MATERIAL |
| S1 fidelity gap | +8.80pp | persists |
| S2 Δ_strength | +12.50pp, wide CI | UNRESOLVED |

Answer: format alone is not enough. The sham kept a +64.81pp gap; the
full scaffold reduced the residual to +3.70pp (negligible). The active
contrast is a bundle — connectivity grammar + verdict forcing — not yet
separated. A residual fidelity gap (+8.80pp derived accuracy) persists
inside the scaffold arm, and strength moderation is unresolved in both
experiments.

## Next

Stage 2 (Mistral-7B-Instruct-v0.3, same graphs, A0+A1) is permitted by
the frozen protocol; it waits only on pinning the exact model revision.
No cross-family generalization claim until it runs. Both test sets are
seen; no tuning on them. Single-model, no-human-QA limitations stand.
