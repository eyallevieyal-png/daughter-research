# Experiment 18 — Structured Enumeration: Frozen Protocol

Daughter track only (independent research). Status at freeze: **built, frozen, ready to
run** on free Kaggle Tesla T4 only, no card, no payment. No model
output exists for Exp18 at freeze time. Thresholds below do not
move after results. Exp12/14/15/16/17 sets are seen and were not
tuned on; Exp18 graphs are fresh (zero overlap verified, §7).
Exp17's verdict stands: INCONCLUSIVE-MANIPULATION. Exp18 does not
re-open or re-score Exp17; it is a new experiment with a new
manipulation.

## 1. Question and what Exp17 actually showed

Exp15: identical graphs under vulnerability vs compatibility skins
flip decisions (gap ≈96.5pp) → H3 interaction. Exp16: all lexical
components contribute with material interactions → CONFIGURAL.
Exp17 asked prior vs evidence-integration via free-form chain
enumeration and returned INCONCLUSIVE-MANIPULATION: gate
D_answer_only = +94.79pp PASS, but the frozen manipulation check
failed (0.12% of enumerate rows with a parsed chain vs ≥50%
required), enumeration induced pred-YES 85–93% in every skin, and
accuracy was ~54%.

Post-hoc diagnostic on Exp17 raw outputs (seen data, descriptive
only, recorded here because it motivates the design): the model
usually *did* emit a chain line, but with bracketed fact IDs
(`[F011] > [F014] … : COMPLETE`) that the frozen parser rejected.
A tolerant reparse finds ≥1 chain in 1639/1728 rows (94.8%).
Substantively, though, the enumeration was not faithful: a single
chain in most rows regardless of k, any-COMPLETE claim in 86.7% of
rows, and the YES saturation above. So Exp17 failed twice: a
parser artefact *and* a real manipulation failure (unfaithful,
single-chain, COMPLETE-primed enumeration). Exp18 must fix both,
and its manipulation check must measure faithfulness, not just
parseability.

Open mechanism question, unchanged: does semantic framing set a
**decision prior** before evidence integration, or bias
**evidence weighting during** integration? Exp18 forces explicit,
structured, exhaustive evidence enumeration before answering. If
the skin gap survives faithful enumeration, a prior account is
supported; if faithful enumeration collapses it, an
integration/weighting account is supported.

## 2. Hypotheses (directional predictions, two-sided tests)

- H-prior: skin gap D (§5) persists materially under structured
  enumeration (residual D_structured ≥ 20pp) and enumeration does
  not materially reduce it (Δ_struct < 20pp).
- H-integration: structured enumeration materially reduces D
  (Δ_struct ≥ 20pp) and residual D_structured falls below
  materiality (< 20pp).
- H-mixed: enumeration materially reduces D but a material
  residual persists (both ≥ 20pp).
- H-null/non-replication: the answer-only skin gap does not
  reproduce on fresh graphs (gate fails); mechanism contrasts are
  then descriptive only.

## 3. Design

Factors:
- **Skin** (within graph): vulnerability / compatibility / neutral,
  verbatim Exp15 tables. Access skin not used.
- **Instruction** (within graph): `answer_only` (verbatim
  Exp7/12/14/15/16/17 answer-first format, early-stop at decision
  token, cap 32) vs `structured_enum` (new, §4).
- **Evidence strength k** (between graph): k ∈ {1,2,3} independent
  candidate chains start→terminal, disjoint intermediates, shared
  endpoints. YES: all k chains complete. NO: every chain broken at
  exactly one link (missing/negated balanced, position rotates).
  Strength is orthogonal to label, as Exp17.
- Hops ∈ {3,4,5}, label balanced in every (k, hops) cell.
- **Verdict-token mapping** (between graph, structured arm only):
  neutral tokens P/Q; half the graphs P=complete/Q=broken, half
  reversed, balanced within every (k,label,hops) cell, same across
  skins. Controls COMPLETE→YES token priming; mapping × answer is
  a preregistered secondary.

N = 432 graphs = 3 k × 2 labels × 3 hops × 24; each graph in
3 skins × 2 instructions = **2,592 blinded rows**, shuffled.
YES/NO 216/216 per (skin, instruction) cell. Seed 20261229 (first
seed tried; leakage gate passed at 54.63% ≤ 55%, no
rerandomization). N=432 vs Exp17's 576: structured rows decode
longer; power §6.

Confound controls: identical construction to Exp17 (total facts
F = 3·hops + {8,9,10}; exactly 4 negated facts per graph; exactly
14 + 2·hops mentioned entities; pad entities disjoint from chain
entities so candidate chains are exactly the k designed chains,
verified by path enumeration). Scaffold parameters shown to the
model in the structured arm (k, link-count range hops−1..hops,
verdict mapping) are all orthogonal to label by construction
(MI = 0 bits each, §7); revealing them cannot leak the label.

Model/execution: Qwen/Qwen2.5-7B-Instruct, revision
`a09a35458c702b33eeacc393d103063234e8bc28`, NF4 explicit (compute
fp16, double-quant off), greedy (temperature 0), batch 1, manual
decode loop. Kaggle free Tesla T4 only (stop on P100); no card,
no paid infrastructure. Decision-step YES/NO logits recorded in
both arms.

Runtime estimate (estimate, not a commitment; Exp17 T4 medians:
answer_only 1.5 s/row, free enumerate 5.3 s median / 6.2 s mean at
~52 output tokens). Structured output is bounded by grammar
(≤ ~90 tokens typical, cap 192): assume ~6–9 s/row.
Smoke 108 × ~7.5 s ≈ 14 min. Test: 1,296 answer_only × 1.5 s
≈ 32 min + 1,296 structured × ~7.5 s ≈ 2.7 h + model
download/load ⇒ **~3–3.5 h total** in one Kaggle session, smoke
included. Resume-only after interruption (same config hash);
never re-run completed rows to improve outcomes.

## 4. Structured enumeration manipulation (the bundle)

Decoding in the structured arm is **grammar-constrained** by logit
masking in the manual decode loop (`exp18/grammar.py`,
`exp18/inference.py::_run_structured`). The assistant turn is
prefilled `CHAINS:\n`; thereafter a state machine admits only:

```
[F011]=1 > [F014]=0 VERDICT: Q
... exactly k lines, each hops-1..hops links ...
ANSWER: YES|NO
```

Free choices left to the model (the measured behaviour): which
fact ID occupies each link slot (only IDs present in the prompt,
no repeat within a line), each link mark `=1` (link holds as
stated) / `=0` (does not hold), chain length within
[hops−1, hops], and the final ANSWER.

Forced by the scaffold (declared, part of the intervention):
exactly k lines (exhaustiveness — no single-chain shortcut),
bracketed ID format (the format the model emitted spontaneously
in Exp17), separators, and the verdict token **logically
consistent** with marks and length: complete-token iff all marks
=1 *and* the chain has the full hops links; a shorter chain is
missing a link, so its verdict is forced to the broken token even
if every present link holds (the NO-missing case). The final
ANSWER is never forced: dissociation between the model's own
verdicts and its answer is a primary mechanism readout.

Declared bundle limitation: Exp18 changes several things vs
Exp17 at once (constrained decoding, exact-k, per-link marks,
neutral counterbalanced verdict tokens, consistency forcing,
tolerant parser). It tests prior vs integration under maximally
faithful enumeration; it does **not** attribute the effect to any
single component. There is no sham/format-only arm (decode-length
and extra-compute confounds are therefore not fully separated);
the neutral skin, the anti-saturation gate M5, and the
verdict-mapping secondary are the partial controls. This is
recorded, not hidden.

## 5. Estimands, gates, manipulation check

For cell (skin, instruction): B = YES-recall − NO-recall
= mean h over balanced graphs, h = +1 pred YES / −1 pred NO
(parse failure = opposite class).
Skin gap D_instruction = B_compatibility − B_vulnerability.

Gate (checked first, not in Holm family):
**G = D_answer_only** pooled over k. Passes iff G ≥ +30pp and
paired bootstrap 95% CI excludes 0. Fail ⇒ NON-REPLICATION.

Manipulation check (checked second; M1–M5, frozen in
`exp18/enumeration.py::MAIN_THRESHOLDS`). All must pass, else
**INCONCLUSIVE-MANIPULATION** and Δ_struct is descriptive only:
- M1 completion: ≥ 98% of structured rows deliver an ANSWER.
- M2 format: ≥ 98% have exactly k parsed lines, all fact IDs
  valid, verdict consistent with marks+length.
- M3 faithfulness (links): pooled link-mark **balanced accuracy**
  ≥ 0.65 (mean of accuracy on holds-facts and on negated facts;
  always-=1 scores 0.50, since only 4 of ~17–25 facts are
  negated).
- M4 faithfulness (verdicts): verdict-derived answer (YES iff any
  chain verdict-complete) accuracy ≥ 0.75.
- M5 anti-YES-saturation: pooled structured pred-YES ∈ [30%,70%]
  and every skin's pred-YES ∈ [20%,80%]. (Exp17: 85–93% per skin
  would fail.) A gap collapse achieved by saturation is not
  evidence of integration.

Primary family (Holm, α = 0.05, two-sided):
- **P1 Δ_struct** = D_answer_only − D_structured (pooled k).
- **P2 D_structured** — residual skin gap under structured
  enumeration.
- **P3 Δ_strength** = mean D_pooled(k=1) − mean D_pooled(k=3),
  D_pooled = per-graph mean of D over the two instructions.

Secondary (descriptive, no claims): B_neutral per instruction;
D by (k, instruction); per-cell accuracy/recalls/pred-YES;
pred-YES shift structured vs answer_only; link balanced accuracy
and exact-chain-set rate by skin; dissociation rates
P(answer NO | verdict-derived YES) and P(answer YES |
verdict-derived NO) by skin; verdict-mapping (P_complete vs
P_broken) pred-YES and derived accuracy; decision-logit margin by
cell; broken-mode and hops profiles; latency.

Inference: paired cluster bootstrap over base graphs, stratified
by (k, label, hops), 10,000 resamples, seed 20261229; percentile
CIs; two-sided bootstrap p-values; Holm over P1–P3.
**Material**: |estimate| ≥ 20pp and Holm p < 0.05.
**Negligible/equivalent**: 90% CI inside ±15pp (non-significance
alone is never equivalence). Parse failure = incorrect; any cell
> 2% triggers an exclude-parse-failures sensitivity analysis. A
graph missing any of its 6 renderings after resume is excluded
from paired contrasts and counted; no imputation.

## 6. Power (planning only)

`scripts/power_simulation.py`: SDs scaled from Exp17 bootstrap
SDs at N=576 (gate 4.15, Δ 5.43, D_enum 3.50, Δ_strength 6.59pp)
by √(576/432): gate ≈4.8, Δ_struct ≈6.3, D_structured ≈4.0,
Δ_strength ≈7.6pp. Material-rule power at N=432: Δ_struct true
25pp → 0.79, true 40pp → ~1.00; D_structured true 25pp → 0.89;
false-material residual at true 10pp → 0.007. Δ_strength remains
a modifier (power 0.26 at true 15pp), not a classification gate.
Structured-arm variance may differ from Exp17's free enumerate;
these are planning numbers, not evidence.

## 7. Dataset integrity (verified at build, GATE_REPORT.md)

- Blinded `tasks_blinded.jsonl` sha256
  `4059eadb49af4cffe1ad92a341b4b6625c447771ee9cd043f00c2358e1fe1870`;
  key `3e3d5e73…`, IR `43c156c1…`, skin tables `c37c2d22…`
  (full hashes in dataset/dataset_manifest.json).
- Leakage audit (observable features, fit half the graphs /
  evaluate other half, per skin×instruction cell): max heuristic
  **54.63%** ≤ 55% gate. MI vs label: skin, instruction, k, hops,
  verdict_map all 0 bits.
- Overlap vs Exp12, Exp14, Exp15, Exp16, Exp17: **zero** fact-text
  overlap, zero instance-name overlap, zero question+facts blob
  overlap against each (dataset/overlap_audit.json). Fresh
  instance prefixes (desert names), disjoint from all prior pools.
- Ground truth re-verified independently from IR; rendered
  polarity matches holds in all 2,592 rows; deterministic rebuild
  identical; skin tables byte-equal to Exp15 source; system prompt
  and answer-only format byte-equal to Exp17.
- Test labels/key/IR never leave the local machine; the Kaggle
  package contains blinded test rows + smoke set (with smoke
  key/IR, §8) + code + docs only (verified by
  scripts/validate_build.py).

## 8. Smoke gate before the full run (frozen order)

A separate smoke set — 36 fresh graphs (disjoint seed 20261230
and name pool), structured arm only, 108 rows — is run **first**
on Kaggle. Its key/IR are published in the package by design so
the gate is computable on Kaggle; smoke graphs never enter the
test set or analysis, and smoke-vs-test overlap is zero (§7).

Smoke thresholds (`SMOKE_THRESHOLDS`, looser for n=108): M1/M2
≥ 95%, M3 link balanced accuracy ≥ 0.60, M4 derived accuracy
≥ 0.70, M5 pooled pred-YES ∈ [25%,75%] and per-skin ∈ [15%,85%],
and all 108 rows scored. `scripts/smoke_gate.py` writes
`results/smoke_gate.json`; `scripts/run_track.py --set test`
refuses to run on GPU unless that file says pass=true, and the
notebook enforces the same order.

If smoke FAILS: **stop. Do not run any test row. Do not patch the
prompt/grammar and re-run within Exp18.** Report
INCONCLUSIVE-MANIPULATION-SMOKE with the M1–M5 detail. A fix
requires a new protocol version and a fresh smoke set; the test
set may be retained only if no test output was ever seen, with
the change documented before any test run. (Local pipeline smoke
— parser/grammar/mock, `scripts/smoke_local.py` — is not a
substitute for the GPU smoke and is never evidence.)

Human QA: not completed, as Exp16/17 — a recorded limitation
(structured-format comprehensibility not human-validated), not a
passed gate. The GPU smoke gate is the operative check.

## 9. Classification (exact, fixed now)

Sign-status per contrast: POS-MATERIAL (≥ +20pp, Holm p < 0.05),
NEG-MATERIAL (≤ −20pp, Holm p < 0.05), SMALL (below materiality;
equivalence reported separately).

Given gate pass and manipulation pass:

| Δ_struct | D_structured | Classification |
|---|---|---|
| POS-MATERIAL | SMALL | INTEGRATION-DOMINANT |
| POS-MATERIAL | POS-MATERIAL | PARTIAL-INTEGRATION-RESIDUAL-PRIOR |
| POS-MATERIAL | NEG-MATERIAL | INTEGRATION-OVERSHOOT |
| SMALL | POS-MATERIAL | PRIOR-DOMINANT |
| SMALL | SMALL | INCONCLUSIVE-SPLIT |
| SMALL | NEG-MATERIAL | INCONCLUSIVE-AUDIT |
| NEG-MATERIAL | POS-MATERIAL | ENUMERATION-BACKFIRES |
| NEG-MATERIAL | SMALL/NEG | INCONCLUSIVE-AUDIT |

Strength modifier appended to non-inconclusive classifications:
+STRENGTH-SENSITIVE / +STRENGTH-REVERSED / +STRENGTH-INSENSITIVE
(90% CI in ±15pp) / +STRENGTH-UNRESOLVED, as Exp17.

Verdicts: **PASS** = mechanism classified (INTEGRATION-DOMINANT,
PARTIAL-INTEGRATION-RESIDUAL-PRIOR, INTEGRATION-OVERSHOOT,
PRIOR-DOMINANT, ENUMERATION-BACKFIRES). **FAIL** =
NON-REPLICATION. **INCONCLUSIVE** = all other outcomes, binding
constraint named. A manipulation or smoke failure is
INCONCLUSIVE, never re-labelled.

What each outcome teaches:
- INTEGRATION-DOMINANT: the skin effect operates during evidence
  integration; faithful structured enumeration removes the
  material gap. Mitigation direction: structured evidence
  enumeration before decision (with the §4 bundle caveat).
- PRIOR-DOMINANT: framing sets a decision prior that even
  faithful enumeration does not materially move; dissociation
  rates quantify answering against one's own verdicts. Mitigation
  must target framing/prior, not reasoning scaffolding.
- PARTIAL: both mechanisms; effect sizes bound each component.
- OVERSHOOT / BACKFIRES: enumeration interacts with framing in
  the opposite direction — new phenomenon, own follow-up design.
- NON-REPLICATION: the Exp15/16/17 effect does not reproduce on
  this fresh set; mechanism claims stop. This does not overturn
  Exp15/16/17 on their own sets.
- INCONCLUSIVE-MANIPULATION(-SMOKE): structured enumeration as
  implemented still does not deliver faithful evidence
  integration (M1–M5 detail says which part); no prior/integration
  claim either way.

Under every outcome: multi-agent/routing remain NO-GO; no
single-component lexical claim (Exp16 CONFIGURAL stands); the
Exp18 test set is seen after execution — no tuning on it.

## 10. Freeze rules

Dataset, smoke set, skin tables, prompts, grammar, runner,
analysis and this classification are frozen and hashed at build
gate (EXP18_EXECUTION_MANIFEST.json), before any GPU run. No
threshold, template, label or prompt changes after seeing
results. Any deviation during execution (interruptions,
environment substitutions) is recorded in the run report, not
absorbed silently.
