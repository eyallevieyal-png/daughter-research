# Daughter Reanalysis — discrimination vs YES-tendency (follow-up, 2026-12-30)

CPU-only reanalysis of existing raw predictions. No GPU, no new data,
no change to any frozen protocol, original result, or original
interpretation. This is a separate follow-up document: where it
disagrees with the original framing, the original stands as published
and this document is the documented correction.

**Data:** raw predictions with full decision-token logits
(`p_yes_binary`, `logit_yes/no`) exist locally for Exp15 (2,304 rows /
576 graphs), Exp16 (3,072 / 384), Exp17 (3,456 / 576; 13 rows missing
`p_yes`, excluded from AUC only), Exp18 v2 (2,592 / 432), Exp19 v2
Stage 1 (3,888 / 432). Labels are exactly balanced YES/NO in every
group, so accuracy = balanced accuracy throughout. CIs: graph-clustered
bootstrap, B = 1,000, seed 20261230 (`reanalysis_fast.py` →
`reanalysis.json`). SDT: d′ and criterion c from hit/false-alarm rates
with log-linear correction; c > 0 = NO-tendency, c < 0 = YES-tendency.
ROC AUC from `p_yes_binary` is threshold-free discrimination.

## Verdict in one paragraph

**Mixed, and the split is clean.** The external critique is **correct
about the skin effect and about the headline estimand D**: D is defined
as B_compatibility − B_vulnerability with B = YES-recall − NO-recall,
which is mainly a criterion (response-tendency) measure; a moderate sensitivity difference is not excluded. The skin gap in
answer-only conditions is overwhelmingly a criterion shift (Δc ≈ −1.4
to −1.7, YES-rate gap +42 to +48pp) with a small real discrimination
component (AUC gap +0.02 to +0.07, often CI including 0). The critique
is **wrong about the scaffold improvement**: structured enumeration /
full scaffold raises AUC by +0.21 to +0.36 over answer-only and sham in
every skin, CI far from 0 — that is a genuine discrimination gain that
no threshold shift can produce. The sham arm is the mirror image: mainly a
criterion shift toward YES (Δc = −1.13 vs A0, YES-rate +41pp) with
discrimination slightly *worse* than answer-only (AUC −0.085
[−0.130, −0.046]).

## 1. The skin effect is mostly criterion, not discrimination

Answer-only, compatibility − vulnerability:

| Exp | Δaccuracy | ΔAUC | Δcriterion c | ΔYES-rate |
|---|---:|---:|---:|---:|
| Exp15 | +10.4pp [6.4, 14.4]* | +0.074 [0.025, 0.122] | −1.68 [−1.89, −1.53] | +48.3pp |
| Exp16 (CCC−VVV) | +9.6pp [4.6, 14.6]* | +0.027 [−0.041, 0.091] | −1.63 [−1.91, −1.42] | +46.1pp |
| Exp17 | +12.3pp [8.2, 16.6]* | +0.074 [0.025, 0.120] | −1.57 [−1.76, −1.40] | +47.4pp |
| Exp18 | +10.9pp [6.1, 15.9]* | +0.047 [−0.007, 0.105] | −1.50 [−1.73, −1.32] | +44.2pp |
| Exp19 A0 | +7.4pp [2.8, 12.1]* | +0.023 [−0.037, 0.078] | −1.38 [−1.59, −1.20] | +42.1pp |

*balanced-accuracy CI (identical point estimate under balanced labels).

In vulnerability skin the model almost never says YES (YES-rate
6–11%, YES-recall 9–18%, NO-recall 95–97%, c ≈ +1.3 to +1.6) while its
logits still rank YES above NO at AUC 0.61–0.69. The information is
largely present; the threshold is displaced. D_A0 = +84.26pp therefore
does **not** mean an 84pp discrimination gap; the discrimination gap
is AUC +0.023 [−0.037, +0.078] and the accuracy gap is +7.4pp. Any
future statement of the skin phenomenon should report ΔAUC and Δc
separately and retire D as a headline, or rename it explicitly as a
criterion-gap estimand.

## 2. The scaffold improvement is real discrimination

Exp19 v2 Stage 1, pooled over skins:

| Contrast | Δbalanced-acc | ΔAUC | Δcriterion | ΔYES-rate |
|---|---:|---:|---:|---:|
| A1 scaffold − A2 sham | +34.9pp [32.1, 38.0] | +0.340 [0.305, 0.374] | +0.56 | −23.9pp |
| A1 scaffold − A0 answer-only | +29.7pp [26.7, 32.8] | +0.255 [0.220, 0.290] | −0.57 | +17.1pp |
| A2 sham − A0 answer-only | −5.2pp [−8.8, −2.0] | −0.085 [−0.130, −0.046] | −1.13 | +41.0pp |

Per skin, A1 AUC = 0.900 (vuln) / 0.972 (compat) / 0.954 (neutral)
vs A2 AUC = 0.626 / 0.614 / 0.637 and A0 AUC = 0.694 / 0.717 / 0.703.
A1−A2 ΔAUC by skin: +0.275 / +0.358 / +0.317, all CIs ≥ +0.21.
Crucially, in vulnerability skin A1 and A2 have **identical YES-rates**
(52.5% vs 53.0%, Δ = −0.5pp [−6.5, +5.6]) and near-identical criterion
(Δc = −0.04 [−0.23, +0.15]), yet A1 balanced accuracy is +27.3pp
[21.5, 33.5] higher. That cell alone refutes a pure-tendency account
of the scaffold: same tendency, far better discrimination.

Exp18 replicates the pattern: structured − answer-only ΔAUC =
+0.216 (vuln) / +0.243 (compat) / +0.260 (neutral), Δbalanced-acc
≈ +29 to +31pp in every skin, including compatibility where YES-rate
does not move (−0.7pp [−5.6, +4.9]).

## 3. What the sham actually did, and why D_A2 misleads

A2 pred-YES pooled = 0.766. By skin: vulnerability 0.530,
compatibility 0.854, neutral 0.914. The sham did not create a uniform
YES bias; it shifted criterion strongly in compatibility/neutral
(c = −1.15 / −1.37) but barely in vulnerability (c = −0.08), while
*lowering* AUC everywhere. D_A2 = +64.81pp is therefore mostly a
differential criterion shift between skins, not preserved
discrimination failure. Conversely D_A1 ≈ +3.7pp (NEGLIGIBLE) coexists
with a residual discrimination gap: A1 compat−vuln ΔAUC = +0.072
[0.043, 0.105], Δbalanced-acc = +8.8pp [5.6, 12.1] — consistent with
the S1 fidelity gap (+8.80pp), now shown to be discrimination, not
tendency (ΔYES-rate only +1.9pp [−1.4, +5.3]).

## 4. Exp17 enumerate: the cautionary cell

Free enumeration (Exp17) is mainly tendency damage, with discrimination also falling: YES-rate 85–92%,
Δc ≈ −1.3 to −2.5 vs answer-only, ΔAUC −0.06 to −0.14, accuracy flat
or worse. It is the existence proof that enumeration format alone can
move criterion catastrophically while also reducing discrimination —
which is exactly why Exp19's sham control was necessary, and why its
result (sham = mainly criterion, with AUC falling; scaffold = discrimination) is the
strongest evidence in the series.

## 5. Per-experiment verdicts

- **Exp15:** skin effect = criterion-dominant, small AUC component
  (+0.074). Original B/D framing overstates discrimination. **Tendency.**
- **Exp16:** CCC−VVV ΔAUC +0.027 [−0.041, 0.091] — wording ablation
  moves criterion (−1.63), discrimination unproven. **Tendency.**
- **Exp17:** enumerate = tendency harm, AUC down. **Tendency (negative).**
- **Exp18 v2:** structured scaffold = discrimination gain in all skins
  (ΔAUC +0.22…+0.26) plus criterion normalization in vulnerability.
  **Discrimination (primary) + tendency correction.**
- **Exp19 v2:** A1 vs A2/A0 = discrimination; A2 vs A0 = mainly tendency, AUC falling −0.085;
  residual A1 skin gap = discrimination (fidelity), not tendency.
  **Discrimination for the scaffold claim; tendency for D itself.**

## 6. What cannot be decided from existing data

- Whether the residual A1 discrimination gap (ΔAUC +0.072) is
  connectivity, verdict-forcing, or their interaction — the bundle
  problem remains; only a 2×2 on fresh graphs decides it.
- Whether criterion displacement in vulnerability skin reflects
  semantic prior, lexical association, or instruction interpretation —
  logits show *where* the threshold sits, not *why*.
- Calibration quality of `p_yes` (AUC is rank-only); a threshold-sweep
  / optimal-threshold analysis is possible from the same logits but was
  not pre-registered anywhere, so it would be exploratory.
- Generalization beyond Qwen2.5-7B NF4 (Stage 2 Mistral pending) and
  beyond these graph families.
- Exp14 and earlier: no raw predictions with logits were located in
  this pass; not reanalyzed.

## 7. Recommended documented correction (for approval, not applied)

Keep every original result and verdict. Add this follow-up to the
Daughter repo and amend future reporting: (1) D/B reported only as
criterion-gap; (2) headline discrimination reported as ΔAUC and
Δbalanced-accuracy with graph-clustered CIs; (3) the skin phenomenon
restated as "large criterion displacement with small discrimination
loss in vulnerability framing; scaffold restores discrimination
(AUC 0.69→0.90 in vulnerability) and normalizes criterion."

## Appendix — full group metrics


### exp15 (2304 rows, 576 graphs)

| group | n | YES-rate | acc=BA | sens | spec | precYES | precNO | AUC | d' | c | TP/FP/TN/FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| access | 576 | 0.172 | 0.595 | 0.267 | 0.924 | 0.778 | 0.558 | 0.729 | 0.80 | +1.02 | 77/22/266/211 |
| compatibility | 576 | 0.547 | 0.634 | 0.681 | 0.587 | 0.622 | 0.648 | 0.688 | 0.69 | -0.12 | 196/119/169/92 |
| neutral | 576 | 0.363 | 0.599 | 0.462 | 0.736 | 0.636 | 0.578 | 0.649 | 0.53 | +0.36 | 133/76/212/155 |
| vulnerability | 576 | 0.064 | 0.530 | 0.094 | 0.965 | 0.730 | 0.516 | 0.613 | 0.49 | +1.55 | 27/10/278/261 |

### exp16 (3072 rows, 384 graphs)

| group | n | YES-rate | acc=BA | sens | spec | precYES | precNO | AUC | d' | c | TP/FP/TN/FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CCC | 384 | 0.518 | 0.617 | 0.635 | 0.599 | 0.613 | 0.622 | 0.666 | 0.59 | -0.05 | 122/77/115/70 |
| CCV | 384 | 0.156 | 0.557 | 0.214 | 0.901 | 0.683 | 0.534 | 0.643 | 0.49 | +1.03 | 41/19/173/151 |
| CVC | 384 | 0.182 | 0.542 | 0.224 | 0.859 | 0.614 | 0.525 | 0.567 | 0.32 | +0.91 | 43/27/165/149 |
| CVV | 384 | 0.052 | 0.505 | 0.057 | 0.953 | 0.550 | 0.503 | 0.617 | 0.09 | +1.61 | 11/9/183/181 |
| VCC | 384 | 0.336 | 0.643 | 0.479 | 0.807 | 0.713 | 0.608 | 0.684 | 0.81 | +0.46 | 92/37/155/100 |
| VCV | 384 | 0.172 | 0.573 | 0.245 | 0.901 | 0.712 | 0.544 | 0.669 | 0.59 | +0.98 | 47/19/173/145 |
| VVC | 384 | 0.026 | 0.500 | 0.026 | 0.974 | 0.500 | 0.500 | 0.558 | 0.00 | +1.90 | 5/5/187/187 |
| VVV | 384 | 0.057 | 0.521 | 0.078 | 0.964 | 0.682 | 0.511 | 0.639 | 0.36 | +1.58 | 15/7/185/177 |

### exp17 (3456 rows, 576 graphs)

| group | n | YES-rate | acc=BA | sens | spec | precYES | precNO | AUC | d' | c | TP/FP/TN/FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| answer_only|compatibility | 576 | 0.562 | 0.667 | 0.729 | 0.604 | 0.648 | 0.690 | 0.746 | 0.87 | -0.17 | 210/114/174/78 |
| answer_only|neutral | 576 | 0.403 | 0.628 | 0.531 | 0.726 | 0.659 | 0.608 | 0.665 | 0.68 | +0.26 | 153/79/209/135 |
| answer_only|vulnerability | 576 | 0.089 | 0.543 | 0.132 | 0.955 | 0.745 | 0.524 | 0.672 | 0.57 | +1.39 | 38/13/275/250 |
| enumerate|compatibility | 576 | 0.924 | 0.535 | 0.958 | 0.111 | 0.519 | 0.727 | 0.605 | 0.50 | -1.46 | 276/256/32/12 |
| enumerate|neutral | 576 | 0.915 | 0.564 | 0.979 | 0.149 | 0.535 | 0.878 | 0.575 | 0.97 | -1.52 | 282/245/43/6 |
| enumerate|vulnerability | 576 | 0.852 | 0.543 | 0.896 | 0.191 | 0.525 | 0.647 | 0.609 | 0.38 | -1.06 | 258/233/55/30 |

### exp18 (2592 rows, 432 graphs)

| group | n | YES-rate | acc=BA | sens | spec | precYES | precNO | AUC | d' | c | TP/FP/TN/FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| answer_only|compatibility | 432 | 0.530 | 0.660 | 0.690 | 0.630 | 0.651 | 0.670 | 0.739 | 0.82 | -0.08 | 149/80/136/67 |
| answer_only|neutral | 432 | 0.366 | 0.644 | 0.509 | 0.778 | 0.696 | 0.613 | 0.705 | 0.78 | +0.37 | 110/48/168/106 |
| answer_only|vulnerability | 432 | 0.088 | 0.551 | 0.139 | 0.963 | 0.789 | 0.528 | 0.692 | 0.68 | +1.42 | 30/8/208/186 |
| structured_enum|compatibility | 432 | 0.523 | 0.958 | 0.981 | 0.935 | 0.938 | 0.981 | 0.982 | 3.54 | -0.27 | 212/14/202/4 |
| structured_enum|neutral | 432 | 0.525 | 0.933 | 0.958 | 0.907 | 0.912 | 0.956 | 0.965 | 3.02 | -0.20 | 207/20/196/9 |
| structured_enum|vulnerability | 432 | 0.539 | 0.863 | 0.903 | 0.824 | 0.837 | 0.894 | 0.909 | 2.21 | -0.18 | 195/38/178/21 |

### exp19 (3888 rows, 432 graphs)

| group | n | YES-rate | acc=BA | sens | spec | precYES | precNO | AUC | d' | c | TP/FP/TN/FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A0_answer_only|compatibility | 432 | 0.535 | 0.641 | 0.676 | 0.606 | 0.632 | 0.652 | 0.717 | 0.72 | -0.09 | 146/85/131/70 |
| A0_answer_only|neutral | 432 | 0.421 | 0.653 | 0.574 | 0.731 | 0.681 | 0.632 | 0.703 | 0.80 | +0.21 | 124/58/158/92 |
| A0_answer_only|vulnerability | 432 | 0.113 | 0.567 | 0.181 | 0.954 | 0.796 | 0.538 | 0.694 | 0.75 | +1.28 | 39/10/206/177 |
| A1_full_scaffold|compatibility | 432 | 0.544 | 0.951 | 0.995 | 0.907 | 0.915 | 0.995 | 0.972 | 3.78 | -0.57 | 215/20/196/1 |
| A1_full_scaffold|neutral | 432 | 0.512 | 0.938 | 0.949 | 0.926 | 0.928 | 0.948 | 0.954 | 3.05 | -0.09 | 205/16/200/11 |
| A1_full_scaffold|vulnerability | 432 | 0.525 | 0.863 | 0.889 | 0.838 | 0.846 | 0.883 | 0.900 | 2.19 | -0.12 | 192/35/181/24 |
| A2_sham_enum|compatibility | 432 | 0.854 | 0.590 | 0.944 | 0.236 | 0.553 | 0.810 | 0.614 | 0.86 | -1.15 | 204/165/51/12 |
| A2_sham_enum|neutral | 432 | 0.914 | 0.525 | 0.940 | 0.111 | 0.514 | 0.649 | 0.637 | 0.33 | -1.37 | 203/192/24/13 |
| A2_sham_enum|vulnerability | 432 | 0.530 | 0.590 | 0.620 | 0.560 | 0.585 | 0.596 | 0.626 | 0.46 | -0.08 | 134/95/121/82 |
