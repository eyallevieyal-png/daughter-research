# AUC Robustness Audit Rule — 2026-12-31 (post hoc)
Committed before computing within-stratum AUC. Board task 153, CPU, existing data, 0 GPU.
Answer-only cells: Exp15 skin, Exp16 CCC vs VVV, Exp17-19 instruction=answer_only skin compat vs vuln.
Strata: Exp17-19 k x hops; Exp15/16 hops only. AUC from YES/NO pairs within stratum, pair-count weighted.
Paired graph bootstrap stratified by design cell and label, 10000 resamples, seed 20261231. Inverse-variance pool five deltas, Q, leave-one-out.
PASS pooled 95% CI>0 and every leave-one-out positive: 'criterion-dominant, with a small discrimination advantage for compatibility in this model'. Else FAIL: 'criterion-dominant; discrimination difference unresolved'.
Report pooled-minus-within shift first. Secondary Holm, z-ROC slope flag outside [0.75,1.25], missing p_yes counts, same rows all metrics.
Frozen classifications unchanged; locked keys local only, never committed.
