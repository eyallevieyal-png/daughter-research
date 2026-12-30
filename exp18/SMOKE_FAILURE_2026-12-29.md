# Exp18 smoke failure — 2026-12-29

Kaggle run (experiment-18-kaggle v1, T4 x2, 981.7s): Phase C smoke
completed 108 records; Phase D `scripts/smoke_gate.py` exited 1;
Phases E/F (test) never ran. No test output was seen.

## Frozen rule (EXP18_PROTOCOL.md §8)
Smoke FAIL = STOP, report INCONCLUSIVE-MANIPULATION-SMOKE, do not
patch prompt/grammar and re-run within Exp18. A fix requires a new
protocol version + fresh smoke set; the test set may be retained
only because no test output was ever seen, documented before any
test run.

## Diagnosis status
Which of M1–M5 failed is in `results/smoke_gate.json` in the Kaggle
Output (44 files), not yet downloaded locally. Format (M1/M2) is
enforced by construction (grammar logit masking: exactly k lines,
valid IDs, consistent verdict), so the likely failure is substantive:
M3 link balanced accuracy <0.60, M4 derived accuracy <0.70, and/or
M5 pred-YES saturation. A plausible mechanism: ending chains at
min_links=hops-1 forces broken verdicts (complete requires
max_links), collapsing derived answers to NO.

## Next steps (in order)
1. Parent browser: download Kaggle Output zip; extract
   `results/smoke_gate.json` + smoke predictions.jsonl locally.
2. Score/diagnose offline against smoke key/IR (published by design):
   per-M values, chain-length distribution, mark accuracy by skin.
3. Build Exp18 v2 (new protocol version): fresh smoke set (new seed),
   retain test set (no test output seen), fix targeted at the failed
   M only (e.g. force exactly max_links per chain if early-ending is
   the cause — removes length choice, declared scaffold change),
   thresholds unchanged.
4. Re-package, smoke first on Kaggle, gate must PASS before test.
