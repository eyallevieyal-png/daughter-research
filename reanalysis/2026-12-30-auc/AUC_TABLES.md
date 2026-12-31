# AUC tables (reanalysis 2026-12-30)

Bootstrap: graph_id cluster resampling, B=1000, seed 20261230. CI95 percentile. AUC from p_yes_binary (YES/NO logits in raw files).

## Group AUC
| Exp | Group | n | AUC | YES rate | Balanced acc | Criterion c |
|---|---|---:|---:|---:|---:|---:|
| exp15 | access | 576 | 0.7285 | 0.1719 | 0.5955 | 1.019 |
| exp15 | compatibility | 576 | 0.6878 | 0.5469 | 0.6337 | -0.124 |
| exp15 | neutral | 576 | 0.6485 | 0.3628 | 0.5990 | 0.362 |
| exp15 | vulnerability | 576 | 0.6134 | 0.0642 | 0.5295 | 1.552 |
| exp16 | CCC | 384 | 0.6656 | 0.5182 | 0.6172 | -0.048 |
| exp16 | CCV | 384 | 0.6434 | 0.1562 | 0.5573 | 1.032 |
| exp16 | CVC | 384 | 0.5667 | 0.1823 | 0.5417 | 0.912 |
| exp16 | CVV | 384 | 0.6171 | 0.0521 | 0.5052 | 1.605 |
| exp16 | VCC | 384 | 0.6840 | 0.3359 | 0.6432 | 0.457 |
| exp16 | VCV | 384 | 0.6687 | 0.1719 | 0.5729 | 0.981 |
| exp16 | VVC | 384 | 0.5578 | 0.0260 | 0.5000 | 1.903 |
| exp16 | VVV | 384 | 0.6391 | 0.0573 | 0.5208 | 1.584 |
| exp17 | answer_only|compatibility | 576 | 0.7460 | 0.5625 | 0.6667 | -0.172 |
| exp17 | answer_only|neutral | 576 | 0.6646 | 0.4028 | 0.6285 | 0.260 |
| exp17 | answer_only|vulnerability | 576 | 0.6724 | 0.0885 | 0.5434 | 1.394 |
| exp17 | enumerate|compatibility | 576 | 0.6047 | 0.9236 | 0.5347 | -1.464 |
| exp17 | enumerate|neutral | 576 | 0.5747 | 0.9149 | 0.5642 | -1.520 |
| exp17 | enumerate|vulnerability | 576 | 0.6092 | 0.8524 | 0.5434 | -1.061 |
| exp18 | answer_only|compatibility | 432 | 0.7390 | 0.5301 | 0.6597 | -0.082 |
| exp18 | answer_only|neutral | 432 | 0.7046 | 0.3657 | 0.6435 | 0.369 |
| exp18 | answer_only|vulnerability | 432 | 0.6924 | 0.0880 | 0.5509 | 1.419 |
| exp18 | structured_enum|compatibility | 432 | 0.9817 | 0.5231 | 0.9583 | -0.269 |
| exp18 | structured_enum|neutral | 432 | 0.9648 | 0.5255 | 0.9329 | -0.197 |
| exp18 | structured_enum|vulnerability | 432 | 0.9088 | 0.5394 | 0.8634 | -0.181 |
| exp19 | A0_answer_only|compatibility | 432 | 0.7172 | 0.5347 | 0.6412 | -0.093 |
| exp19 | A0_answer_only|neutral | 432 | 0.7030 | 0.4213 | 0.6528 | 0.214 |
| exp19 | A0_answer_only|vulnerability | 432 | 0.6944 | 0.1134 | 0.5671 | 1.284 |
| exp19 | A1_full_scaffold|compatibility | 432 | 0.9722 | 0.5440 | 0.9514 | -0.574 |
| exp19 | A1_full_scaffold|neutral | 432 | 0.9538 | 0.5116 | 0.9375 | -0.092 |
| exp19 | A1_full_scaffold|vulnerability | 432 | 0.9004 | 0.5255 | 0.8634 | -0.116 |
| exp19 | A2_sham_enum|compatibility | 432 | 0.6142 | 0.8542 | 0.5903 | -1.145 |
| exp19 | A2_sham_enum|neutral | 432 | 0.6371 | 0.9144 | 0.5255 | -1.374 |
| exp19 | A2_sham_enum|vulnerability | 432 | 0.6257 | 0.5301 | 0.5903 | -0.077 |

## AUC contrasts with CI95
| Contrast | ΔAUC | CI95 | frac≤0 |
|---|---:|---|---:|
| exp15_compatibility_minus_vuln_auc | +0.0744 | [+0.0252, +0.1224] | 0.0 |
| exp15_neutral_minus_vuln_auc | +0.0351 | [-0.0178, +0.0826] | 0.108 |
| exp15_access_minus_vuln_auc | +0.1151 | [+0.0679, +0.1636] | 0.0 |
| exp16_CCC_minus_VVV_auc | +0.0265 | [-0.0406, +0.0908] | 0.226 |
| exp17_enumerate_minus_answer_only_vulnerability_auc | -0.0632 | [-0.1174, -0.0116] | 0.993 |
| exp17_enumerate_minus_answer_only_compatibility_auc | -0.1413 | [-0.1903, -0.0923] | 1.0 |
| exp17_enumerate_minus_answer_only_neutral_auc | -0.0899 | [-0.1456, -0.0386] | 0.998 |
| exp17_compat_minus_vuln_enumerate_auc | -0.0045 | [-0.0634, +0.0521] | 0.559 |
| exp17_compat_minus_vuln_answer_only_auc | +0.0736 | [+0.0250, +0.1196] | 0.002 |
| exp18_structured_enum_minus_answer_only_vulnerability_auc | +0.2164 | [+0.1577, +0.2717] | 0.0 |
| exp18_structured_enum_minus_answer_only_compatibility_auc | +0.2427 | [+0.1914, +0.2938] | 0.0 |
| exp18_structured_enum_minus_answer_only_neutral_auc | +0.2602 | [+0.2093, +0.3081] | 0.0 |
| exp18_compat_minus_vuln_structured_enum_auc | +0.0729 | [+0.0495, +0.1018] | 0.0 |
| exp18_compat_minus_vuln_answer_only_auc | +0.0466 | [-0.0073, +0.1047] | 0.052 |
| exp19_A1_full_scaffold_minus_A2_sham_enum_pooled_auc | +0.3402 | [+0.3055, +0.3737] | 0.0 |
| exp19_A1_full_scaffold_minus_A2_sham_enum_vulnerability_auc | +0.2747 | [+0.2134, +0.3353] | 0.0 |
| exp19_A1_full_scaffold_minus_A2_sham_enum_compatibility_auc | +0.3580 | [+0.3017, +0.4110] | 0.0 |
| exp19_A1_full_scaffold_minus_A2_sham_enum_neutral_auc | +0.3167 | [+0.2625, +0.3726] | 0.0 |
| exp19_A1_full_scaffold_minus_A0_answer_only_pooled_auc | +0.2550 | [+0.2198, +0.2899] | 0.0 |
| exp19_A1_full_scaffold_minus_A0_answer_only_vulnerability_auc | +0.2060 | [+0.1514, +0.2630] | 0.0 |
| exp19_A1_full_scaffold_minus_A0_answer_only_compatibility_auc | +0.2550 | [+0.2093, +0.3051] | 0.0 |
| exp19_A1_full_scaffold_minus_A0_answer_only_neutral_auc | +0.2508 | [+0.1972, +0.3024] | 0.0 |
| exp19_A2_sham_enum_minus_A0_answer_only_pooled_auc | -0.0853 | [-0.1302, -0.0458] | 1.0 |
| exp19_A2_sham_enum_minus_A0_answer_only_vulnerability_auc | -0.0687 | [-0.1429, +0.0003] | 0.973 |
| exp19_A2_sham_enum_minus_A0_answer_only_compatibility_auc | -0.1030 | [-0.1684, -0.0417] | 1.0 |
| exp19_A2_sham_enum_minus_A0_answer_only_neutral_auc | -0.0659 | [-0.1377, -0.0005] | 0.975 |
| exp19_compat_minus_vuln_A0_answer_only_auc | +0.0228 | [-0.0372, +0.0784] | 0.214 |
| exp19_compat_minus_vuln_A1_full_scaffold_auc | +0.0718 | [+0.0432, +0.1053] | 0.0 |
| exp19_compat_minus_vuln_A2_sham_enum_auc | -0.0115 | [-0.0735, +0.0518] | 0.642 |
