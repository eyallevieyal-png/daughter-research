# Exp19 v2 Stage 2 (Board Experiment 4) — scope and provenance, recorded before any output

Approved by Eyal directly 2026-12-31, after Experiment 3. 6 GPU hours, $0, free quota only.

## Scope
Only arms A0 and A1 on Mistral-7B-Instruct-v0.3, same graphs, 2,592 main rows plus frozen smoke.
There is no sham arm, so this tests whether the whole-scaffold effect generalizes.
It does not test on Mistral that enumeration format alone is insufficient.
Any result is reported under the frozen classification, including Gate G failure if Mistral shows no A0 gap. No threshold changes after output.

## Model revision
- Model: mistralai/Mistral-7B-Instruct-v0.3
- Pinned revision: c170c708c41dac9275d15a8fff4eca08d52bab71
- Source: STAGE2_PIN_ADDENDUM.md (2026-12-30), verified against Hugging Face commit page.
- Declared fallback Llama-3.1-8B-Instruct: not used.

## Original protocol draft provenance
- File: exp19/EXP19_PROTOCOL_DRAFT.md (unchanged original, sections 3-4 hold thresholds, M1-M5, classification table)
- SHA-256: cb28dd177280118fc58cb99f9ffab6e7e7847f2f0ae051f9d827dd0ef268eff3
- Last modified (local copy): 2026-12-30 03:39:41 UTC
- HASH_MANIFEST.json from the freeze lists EXP19_PROTOCOL_DRAFT.md with the identical SHA-256 cb28dd177280118fc58cb99f9ffab6e7e7847f2f0ae051f9d827dd0ef268eff3.
- Conclusion: hash match proves the draft is unchanged since the freeze manifest was generated.
