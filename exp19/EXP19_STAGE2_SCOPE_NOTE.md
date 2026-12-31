# Exp19 v2 Stage 2 scope note (Board task 169, Experiment 4)

Committed before any Stage 2 output, 2026-12-31.

- Model: mistralai/Mistral-7B-Instruct-v0.3, pinned revision
  c170c708c41dac9275d15a8fff4eca08d52bab71 (see STAGE2_PIN_ADDENDUM.md).
  Declared fallback Llama-3.1-8B-Instruct not used.
- EXP19_PROTOCOL_DRAFT.md in this folder is the unchanged original draft,
  SHA-256 cb28dd177280118fc58cb99f9ffab6e7e7847f2f0ae051f9d827dd0ef268eff3.
  Its sections 3 and 4 hold the thresholds, M1-M5 checks and classification
  table cited by the frozen files.
- Scope: there is no sham arm in Stage 2, so this tests whether the
  whole-scaffold effect generalizes to Mistral. It does not test on Mistral
  that enumeration format alone is insufficient.
- Design unchanged: arms A0 and A1 only, same graphs, 2,592 rows plus frozen
  smoke, seed 20270120, frozen classification including Gate G failure.
  No threshold changes after output. Locked labels stay offline, never uploaded.
- Resources: free Kaggle T4 inside existing weekly quota, $0, no card.
