# Exp19 Stage 1 smoke — INCONCLUSIVE-MANIPULATION-SMOKE (2026-12-30)

Frozen protocol: EXP19_PROTOCOL_FROZEN.md (frozen 08:54 IST, before output).
Kaggle notebook experiment_19_kaggle_stage1 Version #1 "Stage1 smoke gate FAIL";
private dataset experiment-19-kaggle-package; T4x2. Main NOT run. No patch-rerun
on this smoke set (frozen stop rule). Any continuation = new protocol version
with fresh graphs/smoke, disclosing this seen smoke.

Infrastructure (separate from scientific): notebook referenced nonexistent
scripts/run_experiment.py; real interface run_stage.py + smoke_gate.py used.
bitsandbytes installed (declared dependency). Typo args.i-have_gpu_approval
fixed in working copy and locally. Phase A verify PASS (3,888 rows, locked
absent), Phase B model load PASS. Raw predictions were NOT persisted to Kaggle
Output (0 files) — numbers below are from the saved notebook gate output;
independent raw audit not possible. Recorded limitation.

## Gate results (n=108/arm)
A1_full_scaffold PASS (M1-M5 all true): completion 1.0, format 1.0,
link_balanced_acc 0.8764 (holds 0.9528 / negated 0.8), derived_acc 0.9352,
pred_yes pooled 0.5463 (compat 0.5556 / neutral 0.5278 / vuln 0.5556).

A2_sham_enum FAIL, M5 only: completion 1.0, format 1.0,
link_balanced_acc 0.9152 (holds 0.9734 / negated 0.8571; M3 min 0.5 pass),
derived_acc 0.5556 (ungated by design), pred_yes pooled 0.7778 > 0.75 cap,
per-skin compat 0.9167 and neutral 0.8889 > 0.85 cap, vuln 0.5278.
M5_anti_saturation false; M1-M4 true.

Note (descriptive, smoke only, no claim): A2 free verdict saturated YES in
compatibility/neutral but not vulnerability — the skin asymmetry the sham was
built to measure appears already in smoke; M5 as frozen blocks main regardless.
GPU quota after: 14h55m/30h available. Session stopped, no active run.
