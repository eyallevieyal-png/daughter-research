# Exp19 v2 — Stage 2 revision pin addendum (2026-12-30)

Frozen protocol rule (EXP19_V2_PROTOCOL_FROZEN.md): Stage 2
(Mistral) runs only after Stage-1 manipulation PASS and with the
exact revision pinned before any Stage-2 output. This addendum
records that pin; it changes no estimand, threshold, seed, prompt,
grammar, dataset or analysis rule.

- Stage 1 manipulation: PASS (offline audit 2026-12-30,
  results/EXP19_V2_STAGE1_RESULTS.md;
  results/stage1_manipulation.json pass=true, gate_pass=true).
- Model: mistralai/Mistral-7B-Instruct-v0.3
- Pinned revision: c170c708c41dac9275d15a8fff4eca08d52bab71
- Verification: official Hugging Face model page, Files and
  versions (main), latest commit "Update README.md" c170c70
  (2025-12-03), full SHA on the commit page:
  https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/commit/c170c708c41dac9275d15a8fff4eca08d52bab71
  Verified in browser 2026-12-30 ~19:26 IST. No weights downloaded
  for the pin.
- Declared fallback (Llama-3.1-8B-Instruct): not used.
- Files changed for the pin only: exp19/runner.py STAGES[2].revision,
  config.json models.stage2.revision/note, scripts/make_package.py
  include list (this addendum + results/stage1_manipulation.json).
  Stage-1 package sha256 was
  6958cc1539fde482da7a9b9ececc8fd5d757f5b78d60fa3329a56e5d2a7c5e22;
  HASH_MANIFEST.json remains the Stage-1 frozen manifest and is
  not rewritten.
- Stage 2 design unchanged: A0/A1, same 432 graphs paired,
  2,592 main rows, smoke A1 108 rows gated before main,
  P3 = delta_struct_Mistral MATERIAL + D_A1_Mistral NEGLIGIBLE,
  Holm family becomes 3.
