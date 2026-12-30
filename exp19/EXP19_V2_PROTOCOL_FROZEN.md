# Experiment 19 v2 — Dismantling (FROZEN 2026-12-30, no model output seen)

## Why v2 exists (disclosure)
Exp19 v1 (frozen 2026-12-30 08:54 IST) stopped at smoke:
INCONCLUSIVE-MANIPULATION-SMOKE. A1 passed M1–M5; A2 (sham) failed M5 only
(pred-YES pooled 0.7778 > 0.75 smoke cap; compatibility 0.9167, neutral
0.8889 > 0.85; vulnerability 0.5278; M1–M4 pass). Main was not run, per the
frozen stop rule. That smoke set is SEEN. v2 therefore requires fresh main
graphs AND fresh smoke graphs, and discloses the v1 smoke numbers as design
input only — never as evidence for P1/P2.

## The design flaw v2 fixes (a priori argument, not threshold-shopping)
In v1, M5 (anti-saturation of pred-YES) gated BOTH structured arms. For A1
that is a legitimate manipulation check: the full scaffold forces a derived
verdict, so saturation would mean the forcing failed. For A2 it is not: the
sham's verdict is free by design, and pred-YES asymmetry across skins is the
dependent variable D_A2 that P1 (Δ_sham = D_A2 − D_A1) exists to measure.
Gating A2 on pred-YES ≤ cap therefore gates on the outcome: in the world
where P1 is true (connectivity is the active ingredient, sham ≈ answer-only
bias), A2 saturates YES in compatibility/neutral and the gate blocks the
experiment precisely when the hypothesis holds. Quantified at v1 smoke point
estimates (design input only): P(pass smoke per-skin cap) ≈ 0.075
(compatibility) / 0.205 (neutral); P(pass main cap 0.80 at n=432/skin)
≈ 1.5e-14 / 3.5e-8. Under an A1-like null (p=0.55 all skins) pass prob ≈ 1.
So v1's A2-M5 gate had near-zero power to ever let a true P1 be tested; it
selected for sham-works worlds only. This is outcome-gating / selection bias,
independent of the particular numbers seen.

## v2 changes (only these; everything else = v1 frozen design)
1. A2 M5: REMOVED as a blocking gate (smoke and main). A2 pred-YES pooled and
   per-skin are reported descriptively. One degenerate-only stop remains,
   predeclared: if A2 pred-YES ≥0.98 or ≤0.02 in ALL THREE skins (verdict
   constant regardless of skin — D_A2 unidentifiable, distinct from asymmetric
   saturation), verdict = INCONCLUSIVE-DEGENERATE-A2, stop before Stage 2.
   Asymmetric saturation (e.g. high compatibility, mid vulnerability) is a
   result, not a manipulation failure.
2. A1 M1–M5 unchanged, blocking, same thresholds (smoke relaxed caps as v1;
   main pooled [0.30,0.70], per-skin [0.20,0.80]). A2 M1/M2/M3 unchanged
   (completion/format/link ≥0.50 smoke, ≥0.55 main); A2 M4 ungated as v1.
3. Fresh graphs: main seed 20270120, smoke seed 20270121, separate name
   pools; zero-overlap audit vs Exp12/14/15/16/17/18 AND Exp19 v1 main+smoke.
   Same strata k{1,2,3} × label{YES,NO} × hops{3,4,5}, 24/cell, 432 graphs,
   arms A0/A1/A2 within-graph, same skins, Qwen2.5-7B-Instruct NF4 pinned
   revision as v1. Estimands/thresholds Gate G, P1, P2, S1, S2, bootstrap and
   Holm exactly as v1. Stage 2 (Mistral) still conditional, revision still to
   pin before any Stage-2 output; P3 joins Holm family then (size 3).
4. Infrastructure fix (v1 raw predictions were not persisted; 0 output files,
   no raw audit possible): runner must checkpoint raw predictions per arm to
   Kaggle Output BEFORE the smoke gate is scored, and the gate script must
   fail closed (Infrastructure FAIL, no scientific verdict) if raw files are
   missing or row counts mismatch. Notebook must reference real entry points
   (run_stage.py + smoke_gate.py); declared deps installed in-notebook.
5. Classification unchanged except INCONCLUSIVE-DEGENERATE-A2 added above.
   Scientific FAIL/PASS language applies only after Gate G + A1 manipulation
   pass; smoke fail (A1 or A2 M1–M3) → INCONCLUSIVE-MANIPULATION-SMOKE, stop,
   no patch-rerun on the same smoke set.

## Freeze record (2026-12-30)
- Dataset/smoke regenerated with v2 seeds; tests 20/20; validate_build
  ALL PASS (incl. zero overlap vs Exp12/14-18 and Exp19 v1 main+smoke);
  leakage max heuristic 0.5463 (gate 0.55, limitation noted); sham word
  ratio 0.9885-0.9905. Blinded sha256
  da0b879c11b1767c5892a50d2b4af09af61d7d390bf1155abd3f5aaa9de73f53.
- Red-team completed (RED_TEAM_V2.md): READY TO FREEZE after pre-data
  infrastructure fixes only (main degenerate-A2 stop implemented in
  analysis; notebook always runs from /kaggle/working with raw smoke
  checkpoint before gate; verify_environment fail-closed v2 identity
  asserts; smoke_gate completeness before scoring; config rule text).
  No estimand/threshold/seed/prompt/grammar/dataset change.
- This protocol is FROZEN. Any change requires a new version + fresh
  smoke set. Smoke fail -> INCONCLUSIVE-MANIPULATION-SMOKE (or
  INCONCLUSIVE-DEGENERATE-A2), stop, no patch-rerun on the same set.
- GPU: free Kaggle T4 only, no card. Stage 1 est ~5.5h incl. smoke;
  quota verified 14h55m/30h remaining 2026-12-30 10:27 IST, no active
  run. Stage 2 (Mistral) still blocked until Stage-1 manipulation PASS
  and exact revision pinned before any Stage-2 output.
