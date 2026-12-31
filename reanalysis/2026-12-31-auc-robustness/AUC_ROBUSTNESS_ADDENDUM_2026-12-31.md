# AUC robustness addendum (2026-12-31, documentation only)

No rerun, no verdict change. PASS wording, scoped: criterion-dominant, with a
small discrimination advantage for compatibility in this model, for the wording
tables tested. The CI covers new graphs from these generators, with this model
and these wordings; it does not cover new wordings or models.
Criterion-dominant rests on the 2026-12-30 reanalysis (delta criterion
-1.4 to -1.7), not on this delta-AUC test. Stratification shifts cancel in the
pool (weighted mean about +0.0005) but matter within experiments: Exp19
0.0228 to 0.0141, Exp16 0.0265 to 0.0356. Holm: only Exp15 and Exp17
individually significant; claim is the pooled average.

## Earlier attempt disclosure
A previous unsubmitted attempt used an unstratified bootstrap and omitted
secondaries. It was completed after the rule commit 6302ba9 (2026-12-31
11:45 UTC), reported 2026-12-31 ~12:17 UTC: pooled delta-AUC 0.0522,
95% CI [0.0270, 0.0774], PASS. It did not precede the rule; the submitted
stratified analysis replaces it. Point estimates unchanged.

## Input hashes (SHA-256) and label check
Label consistency by graph_id across skins/arms checked locally 2026-12-31:
0 conflicts in every experiment (Exp15 576 graphs, Exp16 384, Exp17 576,
Exp18 432, Exp19 432). Keys stay private; only hashes recorded.

| exp | predictions sha256 | key sha256 |
|---|---|---|
| exp15 | b78170dff508b4550bb6249313c24fb7f2ca4df051308acee524fe6d3ed61fb4 | cf32d6f8ea6fb70aa7123623b6e3bb1565565a1500584c9aacfd3fbbef5dd4a0 |
| exp16 | 02db03df1225895d9dd8723e86e772b6ca43bc277961339aa03ae004614b5512 | 9d9ea2a09cc110bc4f8e9ad602ad6bfb19a336d9cf328713ffbab1075bf22602 |
| exp17 | 969a48ff5838d93fb1e971e7f786b28142e17334830e263b6b0d05b1bfbeca91 | 1e9ffd8f7c22a5c553050a617335746ebad1e92590f0455ea81f74d524acf5d6 |
| exp18 | 5bf0213a14566ce44cde8371bca29938d9129f5a9d9dab320501d12cd32d2e4f | 3e3d5e7394120ebd3d960539ea77fc8fac7a95317826c40222d5f24bb8fd0708 |
| exp19 | 6fb2062923ff857b47dc4168df96aedbd83b0b71d674024101fcc568f19d2929 | 602ed5c3f5b6c2849a33f69083c7b8a54c7f9c3f7d1be3720556caf2a13de81a |
