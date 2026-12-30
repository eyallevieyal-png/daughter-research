# Exp19 v2 — Red-team (2026-12-30, before freeze, no model output seen)

Scope: EXP19_V2_PROTOCOL_DRAFT.md + built package. Verdict: READY TO FREEZE
after the fixes below (all pre-data, infrastructure/consistency only; no
estimand, threshold, seed, prompt, grammar or dataset change).

## Scientific attacks
1. "Removing A2-M5 after seeing v1 smoke is threshold-shopping."
   Rejected, with disclosure: the argument is a priori (M5 gates on D_A2,
   the P1 estimand itself; P(pass main cap | true P1) ~1e-14/3.5e-8 at v1
   smoke point estimates, ~1 under A1-like null). v1 smoke is SEEN and used
   as design input only; v2 main+smoke graphs are fresh (seeds
   20270120/20270121, zero overlap vs Exp12/14-18 and v1 main+smoke).
   v2 results must be reported as v2, never pooled with v1.
2. "Degenerate bound 0.98 is arbitrary / D_A2 is still estimable at 0.99."
   Partly right: D_A2 ~0 is arithmetically estimable, but a constant
   verdict mimics FORMAT-SUFFICIENT for the wrong reason (accuracy ~50%
   on balanced labels). Stopping as INCONCLUSIVE-DEGENERATE-A2 is the
   conservative direction (blocks a false PASS, cannot create one).
   At smoke n=36/skin, 0.98 means unanimous-only; at main n=432/skin it
   means >=424/432. Asymmetric saturation stays a result.
3. "P1 claim weakens without A2-M5." No: contrast, CIs, materiality
   (>=20pp + Holm), negligible band and Gate G are unchanged. A2 M1-M3
   (completion/format/link) still gate manipulation; only outcome-based
   blocking was removed.
4. Leakage max heuristic 0.5463 vs gate 0.55 is close. Noted as a
   limitation; MI=0 and the heuristic is one of several checks in
   validate_build (ALL PASS). No dataset regeneration to chase the
   heuristic (that would be selection on a diagnostic).
5. Single model family in Stage 1, no human QA, scaffold bundle (no sham
   for A1 itself): unchanged limitations, carried from Exp18/v1.

## Infrastructure findings (fixed before freeze)
6. BUG: main analysis did not implement the degenerate-A2 stop (smoke
   only). A constant-verdict A2 on main would have passed manipulation
   and could classify FORMAT-SUFFICIENT. Fixed in exp19/analysis.py:
   degenerate A2 -> manipulation fail + INCONCLUSIVE-DEGENERATE-A2
   (Gate G still takes precedence), Stage 2 stays locked.
7. BUG RISK: notebook pointed at the v1 dataset slug and could run from
   read-only /kaggle/input (v1 raw predictions were lost). Fixed:
   always copy/extract to /kaggle/working, v2 dataset slug
   (experiment-19-v2-kaggle-package), raw smoke predictions checkpointed
   to /kaggle/working/exp19_v2_raw_checkpoint before gate scoring.
8. verify_environment only printed; a wrong (v1) package would pass
   Phase A silently. Fixed: fail-closed asserts on v2 identity
   (experiment name, seed 20270120, blinded sha256 da0b879c...),
   manifest hashes, 3,888 rows / 1,296 per arm, no leak fields,
   locked files absent on Kaggle, GPU name contains T4 when CUDA present.
9. smoke_gate scored before checking completeness and could hide
   duplicate task_ids. Fixed: raw line count + unique ids + scored rows
   must all equal expected, checked before scoring; missing/short raw =
   Infrastructure FAIL exit 2 (unit-tested).
10. config.json decision_rule still said "M1-M5 per structured arm".
    Corrected to the v2 rule text. No numeric change.

## Verification after fixes
- tests 20/20, validate_build ALL PASS, verify_environment asserts PASS
  locally (locked-file assert applies on Kaggle only, by design).
- Hash manifest + Kaggle package rebuilt after freeze docs added;
  package sha256 recorded in FREEZE_RECORD_V2.md (outside package).
