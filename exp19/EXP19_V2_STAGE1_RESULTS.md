# Experiment 19 v2 — Stage 1 Results (audited 2026-12-30)

## Verdict

- **Infrastructure: PASS**
- **Scientific (Stage 1, frozen protocol): PASS**
- **Classification: `INTEGRATION-CONNECTIVITY+FIDELITY-GAP-PERSISTS+STRENGTH-UNRESOLVED`**
- Gate G PASS, manipulation PASS (A1 M1–M5; A2 M1–M3, M4 ungated,
  M5 descriptive-only in v2), P1 MATERIAL positive, P2 (D_A1) NEGLIGIBLE.
- Stage 2 is unlocked by the manipulation pass, but **not launched here**:
  the exact Mistral-7B-Instruct-v0.3 revision must still be pinned before
  any Stage-2 output (frozen rule). No generalization (P3) claim yet.

תקציר: ב-Stage 1 (Qwen2.5-7B, 432 גרפים, 3,888 שורות) פער-העור ב-A0 היה
+84.26pp, ב-A1 (scaffold מחובר) +3.70pp (זניח), וב-A2 (sham) +64.81pp;
Δ_sham = +61.11pp. כלומר פורמט-המנייה לבדו לא הספיק — החיבוריות/אילוץ-הוורדיקט
הם החבילה הפעילה. נשאר פער fidelity שיורי (+8.80pp), ו-S2 לא הוכרע.

## Provenance

- Kaggle run (parent-supplied): `experiment_19_v2_stage1` Version #2,
  completed, 22,526.9s, T4x2, smoke PASS, GPU quota 8h39m/30h remaining.
  Wall-time/quota were not re-verified from the zip; run manifests record
  `gpu: Tesla T4`.
- Downloaded zip: `browser-download-20261230T165712.900705288Z-0-results.zip`,
  4,157,170 bytes, sha256
  `dac1c275338288c6a86c9ed7ede76e7c6c2d5377f2c5f105880a0b5917da516e`,
  61 files, 18,020,028 bytes uncompressed.
- Extracted (structure preserved) to
  `results/kaggle_v2_2026-12-30/`; predictions live under
  `kaggle_v2_2026-12-30/experiment_19_dismantling/results/exp19_stage1_exp19_<arm>/`.
- Analysis: `scripts/analyze.py --results-dir <extracted results> --n-boot 10000`
  (path adaptation only; no code/threshold change) →
  `kaggle_v2_2026-12-30/experiment_19_dismantling/results/analysis.json`
  (11,508 bytes, sha256
  `3870f8fff0ba093a1226f85d5706e0643770f46290e05dc2bc14efc6686777ee`)
  and `stage1_manipulation.json` (`pass: true`, `gate_pass: true`).
- Frozen protocol: `EXP19_V2_PROTOCOL_FROZEN.md` (sha256
  `212b92e80db3cf0b00be0907fe0876180e58b0ae246e4136228584bae9dbf413`),
  estimands/thresholds as v1 frozen design. Nothing was changed post-hoc.

## Audit reconciliation (independent, from raw)

Predictions files:

| Arm | Rows | Bytes | sha256 |
|---|---:|---:|---|
| A0_answer_only | 1,296 | 1,065,332 | `6fb2062923ff857b47dc4168df96aedbd83b0b71d674024101fcc568f19d2929` |
| A1_full_scaffold | 1,296 | 2,286,452 | `178a9470762d302923c2d8a465db58a4f3b6defc99b7d2541759ec349ec6976b` |
| A2_sham_enum | 1,296 | 2,225,722 | `a7df4a2c13da17548aaaedd8ce947a5cd7b3231033648b0955fa9592eb73ada2` |
| smoke A1 | 108 | 191,563 | `19ced5e86dee0c8f45227f5e0c438f33c3e1346ff2fda46fe95692ab0b24c0ab` |
| smoke A2 | 108 | 186,724 | `2957f39d84482afbc135c5b650baa03db8c89f15965d6573e6dd491632df13a4` |

- Per arm: 1,296 rows = 1,296 unique `task_id`s, 0 duplicates,
  0 missing vs local key, 0 extra vs key; total 3,888/3,888.
  Every graph has all 9 renderings (432 graphs, 0 excluded incomplete).
- Skin × arm: 432 in each of the 9 cells; labels balanced 216 YES / 216 NO
  per cell. Strata k{1,2,3} × label{YES,NO} × hops{3,4,5}: 24 graphs/cell (18 cells).
- Parse failures: **0** in all arms (and 0 in smoke). All rows
  `termination_reason=decision_token`; the final `ANSWER:` in
  `generated_text` matches `prediction` in 3,888/3,888 rows.
  Prediction counts: A0 YES 462/NO 834; A1 YES 683/NO 613; A2 YES 993/NO 303.
- Smoke: A1/A2 108/108 each vs smoke key, 0 missing/extra; the raw-checkpoint
  copies (`exp19_v2_raw_checkpoint/`) are byte-identical to the results copies
  (same sha256 above). `smoke_gate_stage1.json`: pass=true both arms
  (A1 M1–M5; A2 M1–M3, pred-YES pooled 0.8426 descriptive-only in v2).
- Run manifests (all 5): model `Qwen/Qwen2.5-7B-Instruct`,
  requested revision `a09a35458c702b33eeacc393d103063234e8bc28` (= config),
  quantization `4bit_nf4_explicit`, compute fp16, double_quant false,
  temperature 0.0, seed 20270120, prompt_hash
  `36237815c6538357bf7ce1618606e873e75822733a5e9d3af406677b39b0e003` (= config),
  main dataset_sha256 `da0b879c…f53` (= frozen blinded hash),
  smoke dataset_sha256 `fbe46b8c…3a3` (= frozen smoke blinded hash).
  `__huggingface_repos__.json` commitHash equals the pinned revision.
- Hash manifest: of the 45 files in `HASH_MANIFEST.json`, 40 are present in
  the extracted package and **all 40 match**; 5 absent: the two locked files
  (`dataset/key_labels.locked.jsonl`, `dataset/ir.locked.jsonl`, excluded by
  design) and three v1 docs (`BUILD_REPORT.md`, `EXP19_PROTOCOL_DRAFT.md`,
  `EXP19_PROTOCOL_FROZEN.md`, not needed for execution).

Notes / non-blocking discrepancies (exact):

1. Manifests record `resolved_revision: null`; the pin is evidenced by
   `requested_revision` in every manifest plus the HF repos commitHash,
   both equal to the frozen revision. Not a mismatch, but weaker than a
   resolved-revision record.
2. Smoke manifests record seed 20270120 (runner generation seed), while the
   smoke dataset seed in config is 20270121; the smoke dataset hash matches
   the frozen smoke set, so this is a labelling artifact, not a data mismatch.
3. The local `kaggle/experiment_19_kaggle.ipynb` on this machine differs from
   `HASH_MANIFEST.json` (local `b85a6243…`, manifest/extracted `eb3552b2…`);
   the notebook that actually ran (in the zip) matches the frozen manifest.
   All other local frozen files match the manifest.

## Metric definitions (frozen)

Unit = base graph (N=432), paired within-graph. Per skin×arm cell
(n=432, balanced labels): B = YES-recall − NO-recall (pp); equivalently
mean h, h=+1 pred-YES / −1 pred-NO (parse failure = opposite class; none here).
D_arm = B_compatibility − B_vulnerability. Gate G: D_A0 ≥ +30pp and 95% CI > 0.
P1 Δ_sham = D_A2 − D_A1; P2 = D_A1. MATERIAL: |estimate| ≥ 20pp and Holm
p < 0.05 (family size 2 at Stage 1: P1, P2); NEGLIGIBLE: 90% CI inside ±15pp.
S1: A1 derived-accuracy / link balanced-accuracy gap (compatibility −
vulnerability), material iff ≥ 5pp and 95% CI excludes 0. S2:
Δ_strength = Δ_struct(k=3) − Δ_struct(k=1), Δ_struct = D_A0 − D_A1;
resolved iff 95% CI half-width ≤ 10pp; equivalence ±20pp (90% CI).
Inference: paired cluster bootstrap over graphs, stratified (k, label, hops),
10,000 resamples, seed 20270112.

## Results

### Cells (n=432 each; parse failures 0 everywhere)

| Skin | Arm | Accuracy (correct/432) | YES-recall | NO-recall | B (pp) | pred-YES |
|---|---|---:|---:|---:|---:|---:|
| vulnerability | A0 | 0.5671 (245) | 0.1806 | 0.9537 | −77.31 | 0.1134 (49) |
| vulnerability | A1 | 0.8634 (373) | 0.8889 | 0.8380 | +5.09 | 0.5255 (227) |
| vulnerability | A2 | 0.5903 (255) | 0.6204 | 0.5602 | +6.02 | 0.5301 (229) |
| compatibility | A0 | 0.6412 (277) | 0.6759 | 0.6065 | +6.94 | 0.5347 (231) |
| compatibility | A1 | 0.9514 (411) | 0.9954 | 0.9074 | +8.80 | 0.5440 (235) |
| compatibility | A2 | 0.5903 (255) | 0.9444 | 0.2361 | +70.83 | 0.8542 (369) |
| neutral | A0 | 0.6528 (282) | 0.5741 | 0.7315 | −15.74 | 0.4213 (182) |
| neutral | A1 | 0.9375 (405) | 0.9491 | 0.9259 | +2.31 | 0.5116 (221) |
| neutral | A2 | 0.5255 (227) | 0.9398 | 0.1111 | +82.87 | 0.9144 (395) |

Neutral B (pp): A0 −15.74, A1 +2.31, A2 +82.87 (descriptive).

### Contrasts (pp; bootstrap as above)

| Estimand | Estimate | 95% CI | 90% CI | p (two-sided) | Holm p | Status |
|---|---:|---|---|---:|---:|---|
| Gate G = D_A0 | +84.26 | [74.54, 93.98] | [75.93, 92.13] | 0.0000 | — | PASS (≥30, CI>0) |
| D_A1 (P2) | +3.70 | [−2.78, 10.19] | [−1.85, 9.26] | 0.2924 | 0.2924 | NEGLIGIBLE |
| D_A2 | +64.81 | [54.63, 75.46] | [56.02, 73.61] | 0.0000 | — | MATERIAL |
| P1 Δ_sham = D_A2−D_A1 | +61.11 | [48.61, 74.07] | [50.46, 71.76] | 0.0000 | 0.0000 | MATERIAL positive |
| Δ_struct = D_A0−D_A1 | +80.56 | [69.44, 91.67] | [71.30, 89.81] | 0.0000 | — | MATERIAL |
| S1 derived gap | +8.80 | [5.56, 12.04] | [6.02, 11.34] | 0.0000 | — | material (S1 rule) |
| S1 link gap | +10.62 | [5.27, 15.74] | [6.15, 14.91] | 0.0000 | — | material (S1 rule) |
| S2 Δ_strength (Stage 1) | +12.50 | [−15.28, 38.89] | [−11.11, 34.72] | 0.4038 | — | UNRESOLVED |

p = 0.0000 means 0/10,000 bootstrap resamples crossed 0 (resolution limit),
not a literal zero. S2: CI95 half-width 27.09pp > 10pp precision criterion;
90% CI not inside ±20pp → STRENGTH-UNRESOLVED stands.
D by k (pp): A0 k1 72.22 / k2 95.83 / k3 84.72; A1 5.56 / 0.00 / 5.56;
A2 34.72 / 66.67 / 93.06 (n=144 graphs per k).

### Manipulation (main, n=1,296/arm)

| Check | A1 full scaffold | Threshold | A2 sham | Threshold |
|---|---:|---|---:|---|
| M1 completion | 1.0000 | ≥0.98 ✓ | 1.0000 | ≥0.98 ✓ |
| M2 format | 1.0000 | ≥0.98 ✓ | 1.0000 | ≥0.98 ✓ |
| M3 link balanced acc | 0.8902 (holds 0.9493, 7613/8020; negated 0.8311, 507/610) | ≥0.65 ✓ | 0.8634 (holds 0.9690, 8138/8398; negated 0.7578, 291/384) | ≥0.55 ✓ |
| M4 derived acc | 0.9228 | ≥0.75 ✓ | 0.5347 | ungated (reported) |
| M5 pred-YES pooled / per-skin | 0.5270; vuln 0.5255, comp 0.5440, neutral 0.5116 | pooled [0.30,0.70], skin [0.20,0.80] ✓ | 0.7662; vuln 0.5301, comp 0.8542, neutral 0.9144 | descriptive-only (v2) |

A2 degenerate stop: pred-YES is not ≥0.98 or ≤0.02 in all three skins →
not degenerate; the asymmetric saturation (high compatibility/neutral,
mid vulnerability) is a result, exactly the v2 design case.
A1 by skin: derived acc vuln 0.8657 / comp 0.9537 / neutral 0.9491;
exact chain-set rate vuln 0.3380 / comp 0.3866 / neutral 0.3194;
link balanced acc vuln 0.8006 / comp 0.9068 / neutral 0.9626.
A2 exact chain-set rate ≈ 0.028–0.039 per skin (sham, as designed).

## Independent recomputation

All headline numbers were recomputed from the raw predictions + local key/IR
with a separate implementation (own chain parser, own stratified bootstrap,
no `exp19` imports): cell accuracies/recalls/B, D per arm and per k, Gate G,
P1, P2, Δ_struct, S1 gaps, S2, M1–M5, Holm — **every value matches
`analysis.json` exactly** at reported precision (point estimates, both CIs,
p-values, boot SDs). An alternate-seed bootstrap (20270113) gives materially
identical CIs (e.g. P1 95% CI [48.61, 73.61] vs [48.61, 74.07]); no verdict
is seed-sensitive. No discrepancies between raw data and `analysis.json`.

## Classification logic

Gate G PASS → not degenerate-A2 → manipulation PASS → P1 MATERIAL positive
and D_A1 NEGLIGIBLE ⇒ base `INTEGRATION-CONNECTIVITY`. S1 derived gap
material ⇒ `+FIDELITY-GAP-PERSISTS`. S2 precision unmet ⇒
`+STRENGTH-UNRESOLVED`. Verdict PASS (Stage 1 only).
Interpretation, bounded: enumeration format/length alone (A2 sham) did not
remove the skin gap (D_A2 +64.81pp); the connected scaffold bundle
(connectivity grammar + forced verdict, A1) did (D_A1 +3.70pp, negligible).
A1−A2 isolates connectivity+verdict-forcing as a bundle, not connectivity
alone. A residual fidelity gap persists inside A1 (derived/link accuracy
lower under vulnerability), and strength moderation by k is unresolved.

## Limitations

- Single model family so far (Qwen2.5-7B-Instruct NF4, one pinned revision);
  no cross-family generalization until Stage 2 (P3) runs.
- Scaffold bundle: A1 vs A2 contrasts connectivity + verdict-forcing jointly;
  the design does not separate those two ingredients.
- No human QA (recorded limitation, as Exp16/18); labels are programmatic.
- Exact chain-set rate in A1 is only ~0.32–0.39 despite derived acc 0.92;
  the verdict is usually right without the exact designed chain set.
- Leakage heuristic max 0.5463 vs gate 0.55 at freeze (limitation noted then).
- This test set is now SEEN: no tuning on it; any protocol change needs a
  new version + fresh graphs/smoke.
- Kaggle wall-time/quota above are parent-supplied, not re-derived from the zip.

## Next step

Stage 2 (Mistral-7B-Instruct-v0.3, A0/A1, same graphs paired, 2,592 rows +
smoke) is unlocked by the Stage-1 manipulation PASS. Before any Stage-2
output: pin the exact Mistral revision in config/runner (declared fallback
Llama-3.1-8B-Instruct), then run on free Kaggle T4 only (est ~3.8h; quota
8h39m/30h remaining per parent). P3 then joins the Holm family (size 3),
and S2 pools across stages only if P3 passes. Not launched in this audit.
