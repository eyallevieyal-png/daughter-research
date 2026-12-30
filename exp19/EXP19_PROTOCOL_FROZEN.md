# Experiment 19 — Dismantling + Generalization (FROZEN 2026-12-30 08:54 IST)

Frozen under the lab-director mandate (2026-12-28/29), before any Exp19
model output exists. Supersedes EXP19_PROTOCOL_DRAFT.md; draft preserved
unchanged. Any threshold/design change after output is seen = new protocol
version with fresh graphs. Exp18 test set is SEEN — no tuning on it.
Multi-agent/routing NO-GO. No human QA (recorded limitation, as Exp16/18).

## Freeze decisions (BUILD_REPORT §"החלטות בנייה" 1–7, resolved)
1. hops {3,4,5} — as Exp18 actually ran. Draft text "{2,3,4} as Exp18" was
   a draft error; A1 must be an exact Exp18 replication arm and the power
   calculations assume Exp18 strata. Built and frozen as {3,4,5}.
2. Main seed 20270110; smoke seed 20270111, separate name pools. Approved.
3. Smoke gates A2: M1/M2 ≥0.95, M3 ≥0.50, M4 ungated (verdict free by
   design), M5 smoke ranges. Declared before any output.
4. Bootstrap seed 20270112, 10,000 paired cluster resamples stratified
   k×label×hops; Holm family size 2 until Stage 2 exists, then 3 (P3 joins).
5. FIDELITY-GAP-PERSISTS decided by S1 derived-accuracy gap (primary);
   link gap reported with its own material flag.
6. A2 prompt: connectivity instruction removed, verdict defined as the
   model's judgment; P/Q tokens keep counterbalanced complete/broken
   meaning. A1−A2 contrast = connectivity+verdict-forcing as a bundle.
7. Stage 2 Mistral-7B-Instruct-v0.3 revision NOT yet pinned:
   runner refuses HF Stage 2 until pinned. Pinning (or declared fallback
   Llama-3.1-8B-Instruct) must be recorded before any Stage-2 output.
   Stage 2 runs only if Stage 1 manipulation gates pass in offline analysis.

## Design (unchanged from draft §2–§6, as built)
Fresh graphs seed 20270110, zero overlap vs Exp12/14/15/16/17/18 verified
(dataset/overlap_audit.json). Strata k{1,2,3} × label{YES,NO} × hops{3,4,5},
24 graphs/cell, 432 graphs. Skins vulnerability/compatibility/neutral.
Arms within-graph: A0 answer-only, A1 full Exp18 v2 scaffold (connected
grammar, [NONE]=0, link marks, P/Q counterbalanced, forced verdict),
A2 sham (exactly-k, format/length-matched ±5%, any fact ID any slot,
verdict free). Stage 1 Qwen2.5-7B-Instruct NF4 revision
a09a35458c702b33eeacc393d103063234e8bc28: 3,888 rows + 216 smoke.
Stage 2 (conditional): Mistral, same graphs paired, A0/A1, 2,592 rows.

Estimands/thresholds exactly as draft §3 (Gate G D_A0 ≥+30pp CI>0;
P1 Δ_sham=D_A2−D_A1 material ≥20pp + Holm p<0.05; P2 D_A1 negligible
90% CI in ±15pp; P3 Mistral Δ_struct material + D_A1 negligible;
S1 fidelity gaps material ≥5pp + 95% CI excludes 0; S2 strength precision
half-width ≤10pp, equivalence ±20pp). Manipulation M1–M5 as draft §4
(A2 M3 main ≥0.55, M4 ungated). Smoke fail → INCONCLUSIVE-MANIPULATION-
SMOKE, stop, no patch-rerun on same smoke set. Gate G fail →
INCONCLUSIVE-GATE. Classification table as draft §3.

## Build verification at freeze (2026-12-30, rerun)
- unittest: 17/17 PASS. validate_build.py: ALL PASS (44 checks).
- Leakage max heuristic 0.5139 vs gate 0.55; MI vs label = 0 all factors.
- Sham prompt word ratio A2/A1 0.9884–0.9905 (token ratio rechecked at smoke).
- Kaggle package sha256 6abe0ee70a8f706c3987c5b3dd828e7f589e6ff650cd3129b10cb288cc4963b6;
  excludes locked main key/IR, includes smoke key/IR by design.
- HASH_MANIFEST.json covers 40 files as built.

## GPU
Free Kaggle T4 only, no card. Stage 1 est ~5.5h incl. smoke; quota last
observed 15h33m/30h remaining (2026-12-30).
Checkpoint per arm. Labels analyzed offline only; never upload locked files.
