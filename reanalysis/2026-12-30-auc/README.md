# Daughter reanalysis — AUC / criterion decomposition (2026-12-30)

Post-hoc reanalysis of Exp15–Exp19. Original frozen protocols, results and
conclusions are unchanged; this folder is a new, labelled analysis.

## Contents
- `raw/` — raw prediction files (JSONL) for Exp15, Exp16, Exp17, Exp18 (v2)
  and Exp19 v2 Stage 1 arms A0/A1/A2. Every row carries `logit_yes`,
  `logit_no`, `p_yes_binary`, `p_yes_full_vocab`, `prediction`, `task_id`.
  Rows: Exp15 2,304; Exp16 3,072; Exp17 3,456 (13 rows missing p_yes);
  Exp18 2,592; Exp19 1,296 per arm.
- `analysis/reanalysis_original.py`, `analysis/reanalysis_fast.py` — exact
  code used. `reanalysis_fast.py` produced `analysis/reanalysis.json`.
- `AUC_TABLES.md` — group AUC and AUC contrasts with CI95.
- `DAUGHTER_REANALYSIS_YES_BIAS.md` — full report.
- `SHA256SUMS` — sha256 of every file in this folder.

## Method
AUC from `p_yes_binary`; SDT criterion c with log-linear correction.
Bootstrap: graph_id cluster resampling (all rows of a sampled graph included
with multiplicity), B=1000, seed 20261230, percentile CI95.

## Labels
Prediction files contain no ground-truth labels. The locked label keys
(`key_labels.locked.jsonl`) are deliberately NOT included, per protocol.
The analysis code joins predictions to the local locked key by task_id;
to rerun end-to-end, supply the key files at the paths in
`reanalysis_original.py` (adjust BASE). AUC tables and reanalysis.json are
included so the numbers can be checked against the raw logits once labels
are available to the checker.

## Exp19 hash verification
sha256 of the three Exp19 prediction files match
`exp19/EXP19_V2_STAGE1_RESULTS.md` exactly:
A0 6fb20629…, A1 178a9470…, A2 a7df4a2c… (full hashes in SHA256SUMS).

## Limitations
Single model family (Qwen2.5-7B, NF4 where applicable), no human QA,
post-hoc estimand reinterpretation, sets are seen and must not be tuned on.

## Split raw files

Files over the upload limit were split by line; concatenation restores the exact original bytes.

- `raw/exp16_predictions.jsonl` split into 2 parts (exp16_predictions.jsonl.part1, exp16_predictions.jsonl.part2); reassemble with `cat exp16_predictions.jsonl.part* > exp16_predictions.jsonl`. Original sha256: `02db03df1225895d9dd8723e86e772b6ca43bc277961339aa03ae004614b5512`
- `raw/exp17_predictions.jsonl` split into 2 parts (exp17_predictions.jsonl.part1, exp17_predictions.jsonl.part2); reassemble with `cat exp17_predictions.jsonl.part* > exp17_predictions.jsonl`. Original sha256: `969a48ff5838d93fb1e971e7f786b28142e17334830e263b6b0d05b1bfbeca91`
- `raw/exp18_predictions.jsonl` split into 2 parts (exp18_predictions.jsonl.part1, exp18_predictions.jsonl.part2); reassemble with `cat exp18_predictions.jsonl.part* > exp18_predictions.jsonl`. Original sha256: `5bf0213a14566ce44cde8371bca29938d9129f5a9d9dab320501d12cd32d2e4f`
- `raw/exp19_A1_full_scaffold_predictions.jsonl` split into 2 parts (exp19_A1_full_scaffold_predictions.jsonl.part1, exp19_A1_full_scaffold_predictions.jsonl.part2); reassemble with `cat exp19_A1_full_scaffold_predictions.jsonl.part* > exp19_A1_full_scaffold_predictions.jsonl`. Original sha256: `178a9470762d302923c2d8a465db58a4f3b6defc99b7d2541759ec349ec6976b`
- `raw/exp19_A2_sham_enum_predictions.jsonl` split into 2 parts (exp19_A2_sham_enum_predictions.jsonl.part1, exp19_A2_sham_enum_predictions.jsonl.part2); reassemble with `cat exp19_A2_sham_enum_predictions.jsonl.part* > exp19_A2_sham_enum_predictions.jsonl`. Original sha256: `a7df4a2c13da17548aaaedd8ce947a5cd7b3231033648b0955fa9592eb73ada2`
