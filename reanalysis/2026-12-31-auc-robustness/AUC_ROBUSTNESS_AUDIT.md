# AUC robustness audit (Board task 153, Experiment 3)

Post hoc, labelled new. Frozen Exp15-Exp19 protocols and classifications unchanged.
Rule committed before computing: 6302ba995ca6398b3051dd809558662dc5cdfd62.
0 GPU, $0. Answer-only compatibility minus vulnerability delta-AUC.
Strata: Exp17-19 k x hops; Exp15/16 hops only (Exp16 CCC vs VVV).
Within AUC per skin is the pair-count-weighted average of stratum AUCs.
Bootstrap: paired graph resampling stratified by design cell x label, B=10000, seed 20261231.
Pooling: inverse-variance across experiments using bootstrap SEs, normal 95% CI.

## Pooled-minus-within shift (reported first)

| experiment | shift |
|---|---|
| Exp15 | +0.0006 |
| Exp16 | -0.0090 |
| Exp17 | +0.0069 |
| Exp18 | -0.0077 |
| Exp19 | +0.0087 |

## Primary

Within-stratum delta-AUC: Exp15 0.0737, Exp16 0.0356, Exp17 0.0667, Exp18 0.0542, Exp19 0.0141.
Inverse-variance pooled delta 0.0523, 95% CI [0.0281, 0.0764].
Leave-one-experiment-out pooled estimates all positive (0.0451 to 0.0602).
Verdict: PASS. Wording: criterion-dominant, with a small discrimination advantage
for compatibility in this model.

## Secondary (cannot change verdict)

- Cochran Q = 3.03, df 4.
- Holm p-values: Exp15 0.014, Exp17 0.032, Exp18 0.181, Exp16 0.508, Exp19 0.635.
- Pool without Exp15 and Exp17: 0.0350, 95% CI [0.0012, 0.0688].
- z-ROC slopes per skin 0.945 to 1.158; no slope CI wholly outside [0.75, 1.25]
  (full table in auc_robustness.json).
- Tied-pair share: compatibility 0.0109-0.0125, vulnerability 0.0191-0.0225.
- Missing p_yes scores: 0 in every design cell and skin checked.

## Limitations

Single model family as in the frozen experiments; post hoc analysis of seen data;
locked label keys were read locally only and are not in this repository;
the script reads the local experiment folders, so rerunning needs those raw files
plus the locked keys. No human QA. This does not change any frozen classification.
