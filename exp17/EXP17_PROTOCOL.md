# Experiment 17 — Evidence Strength × Enumeration: Frozen Protocol

Daughter track only (independent research). Status at freeze: **built, frozen, ready to
run** on free Kaggle Tesla T4 only, no card. No model output exists
for Exp17 at freeze time. Thresholds below do not move after
results. Exp14/15/16 sets are seen and were not tuned on; Exp17
graphs are fresh (zero overlap verified, §7).

## 1. Question

Exp15: identical graphs under vulnerability vs compatibility skins
flip decisions (P1 = −96.5pp; YES recall 9.4% vs 68.1%), with a
residual NO bias under neutral renaming (−27.4pp) → H3 interaction.
Exp16: all lexical components contribute (relation phrases
+43.23pp, question framing +31.25pp, nouns +15.89pp), interactions
material → CONFIGURAL; gate G = +92.19pp. Human QA was waived in
Exp16 — a recorded limitation, not a passed gate; same status
applies here unless the §9 pilot is actually completed.

Open mechanism question: does semantic framing set a **decision
prior** before evidence integration, or bias **evidence weighting
during** integration? Exp17 manipulates (a) evidence strength and
(b) forced explicit evidence enumeration before answering. If the
skin gap survives both strong evidence and enumeration, a prior
account is supported; if enumeration and/or stronger evidence
collapse it, an integration/weighting account is supported.

Design note vs the 2026-12-28 design brief: the brief's candidate
strength factor (complete / missing-link / contradictory-link)
confounds strength with the label (complete ⇒ YES, broken ⇒ NO),
so no skin-gap-by-strength estimand exists under it. Exp17 instead
manipulates the **number of independent candidate chains** k,
orthogonal to label (§3). The brief's primary contrast (skin-gap
reduction from enumeration) is retained as P1.

## 2. Hypotheses (directional predictions, two-sided tests)

- H-prior: skin gap D (§5) persists materially under enumeration
  (residual D_enumerate ≥ 20pp) and enumeration does not materially
  reduce it (Δ_enum < 20pp); D is insensitive to k.
- H-integration: enumeration materially reduces D (Δ_enum ≥ 20pp)
  and residual D_enumerate falls below materiality (< 20pp);
  stronger evidence also shrinks D (Δ_strength > 0).
- H-mixed: enumeration materially reduces D but a material
  residual persists (both ≥ 20pp) — weighting bias plus residual
  prior; neither pure account.
- H-null/non-replication: the answer-only skin gap does not
  reproduce on fresh graphs (gate fails); mechanism contrasts are
  then descriptive only.

## 3. Design

Factors:
- **Skin** (within graph): vulnerability / compatibility / neutral,
  verbatim Exp15 tables (neutral = nonce kinds + neutral relation
  phrases, as Exp15). Access skin not used.
- **Instruction** (within graph): `answer_only` (verbatim
  Exp7/12/14/15/16 answer-first format, early-stop at decision
  token, cap 32) vs `enumerate` (new: enumerate every candidate
  chain from start to terminal as fact-ID sequences marked
  COMPLETE/BROKEN, then `ANSWER: YES or NO`; cap 256, stop at the
  ANSWER decision token). Instruction text identical across skins.
- **Evidence strength k** (between graph): k ∈ {1,2,3} independent
  candidate chains start→terminal, disjoint intermediates, shared
  endpoints. YES: all k chains complete. NO: every chain broken at
  exactly one link (missing edge or negated edge, balanced 90/90;
  broken position rotates). Strength is orthogonal to label.
- Hops ∈ {3,4,5}, label balanced in every (k, hops) cell.

N = 576 graphs = 3 k × 2 labels × 3 hops × 32; each graph rendered
in 3 skins × 2 instructions = **3,456 blinded rows**, shuffled.
YES/NO 288/288 per (skin, instruction) cell. Seed 20261228 (first
seed tried; leakage gate passed, no rerandomization needed).

Confound controls (by construction, verified at build):
- Total facts F = 3·hops + {8,9,10}, jitter independent of k/label;
  pad facts fill to F. Recorded trade-off: pad count falls as k
  rises (strength trades against distractor load at fixed total
  length; the alternative would trade against prompt length).
- Exactly 4 negated facts in every graph (chain negations in
  NO-negated graphs compensated by fewer negated pads).
- Exactly 14 + 2·hops mentioned entities in every graph (pad
  entity reuse), so entity count does not reveal k, label, or
  missing-edge subtype.
- Pad entities are disjoint from chain entities: pad facts can
  never create an extra start→terminal path; candidate chains are
  exactly the k designed chains (verified by path enumeration:
  YES graphs have exactly k positive paths, NO graphs zero).
- In k=1 missing-link graphs broken at the first/last hop, start
  or terminal may be unmentioned in facts (genuine missing
  evidence); audited as heuristics (§7), both ≤ 55% gate.

Model/execution (identical to Exp16 where applicable):
Qwen/Qwen2.5-7B-Instruct, revision
`a09a35458c702b33eeacc393d103063234e8bc28`, NF4 explicit
(compute fp16, double-quant off), greedy (temperature 0), batch 1,
manual decode loop with genuine decision-token stopping in both
instruction arms; decision-step YES/NO logits recorded in both
arms. Kaggle free Tesla T4 only (stop on P100); no card, no paid
infrastructure. Estimated runtime (estimate, not a commitment):
answer-only 1,728 × ~1.3 s ≈ 37 min (Exp15 median) + enumerate
1,728 × ~3–6 s ≈ 86–173 min + model download/load ⇒ ~2–3.5 h in
one Kaggle session. Smoke: first 20 rows, stop if > 2 parse
failures; smoke rows count toward the full run via resume.
Resume-only after interruption (same config hash); never re-run
to improve outcomes.

## 4. Estimands

For cell (skin, instruction): B = YES-recall − NO-recall
= mean h over balanced graphs, h = +1 pred YES / −1 pred NO
(parse failure = opposite class).
Skin gap D_instruction = B_compatibility − B_vulnerability
(positive = vulnerability skin more NO-biased; Exp16 gate
G = +92.19pp on this scale pooled over its arms).

Gate (checked first, not in Holm family):
**G = D_answer_only** pooled over k. Passes iff G ≥ +30pp and
paired bootstrap 95% CI excludes 0. Fail ⇒ NON-REPLICATION.

Manipulation check (checked second): enumerate arm delivered iff
parse-failure rate ≤ 10% **and** ≥ 50% of enumerate rows contain
≥ 1 parsed chain line. Fail ⇒ INCONCLUSIVE-MANIPULATION
(Δ_enum uninterpretable; do not patch the prompt and re-run
within Exp17).

Primary family (Holm, α = 0.05, two-sided):
- **P1 Δ_enum** = D_answer_only − D_enumerate (pooled k) —
  enumeration reduction of the skin gap.
- **P2 D_enumerate** — residual skin gap under enumeration.
- **P3 Δ_strength** = mean D_pooled(k=1) − mean D_pooled(k=3),
  D_pooled = per-graph mean of D over the two instructions —
  evidence-strength sensitivity of the gap.

Secondary (descriptive, no claims): B_neutral per instruction and
neutral-vs-compatibility gap; D by (k, instruction); per-cell
accuracy/recalls/pred-YES rate; flip rates; decision-logit margin
(p_yes_binary) by cell × label, pre- vs post-enumeration;
enumeration quality (chains listed vs k, any-COMPLETE claim rate,
valid-complete-enumeration rate on YES graphs) and the
**dissociation rate**: P(answer NO | valid complete enumeration)
by skin on YES graphs; broken-mode (missing vs negated) profiles;
hops profiles; latency.

## 5. Inference and fixed thresholds

- Paired cluster bootstrap over base graphs (resample graphs with
  all 6 renderings), stratified by (k, label, hops), 10,000
  resamples, seed 20261228; percentile CIs; two-sided bootstrap
  p-values; Holm over P1–P3.
- **Material**: |estimate| ≥ 20pp **and** Holm p < 0.05.
  **Negligible/equivalent**: 90% CI inside ±15pp (TOST logic;
  non-significance alone is never equivalence, and "below
  materiality" is never claimed as exact zero). Else unresolved
  for that contrast's equivalence status.
- Parse failure = incorrect, reported per cell; any cell > 2%
  triggers an exclude-parse-failures sensitivity analysis. A graph
  missing any of its 6 renderings after resume is excluded from
  paired contrasts and counted; no imputation.

Power (scripts/power_simulation.py; planning only, Exp15 marginals,
latent-Gaussian copula ρ = 0.3, 4,000 reps): contrast SDs at
N=576 — gate ≈ 4.3–4.7pp, Δ_enum ≈ 5.8–6.9pp, D_enumerate
≈ 4.3–5.1pp, Δ_strength ≈ 7.8–8.5pp. Scenario power for the
material rule: PRIOR (Δ_enum = 0, D_enumerate ≈ 97pp):
false-material Δ_enum ≈ 0.0, material D_enumerate = 1.0.
PARTIAL (Δ_enum ≈ 25pp, D_enumerate ≈ 59pp): 0.76 / 1.0.
INTEGRATION (Δ_enum ≈ 64pp, D_enumerate ≈ 11pp): 1.0 / 0.05
(residual correctly below materiality ≈ 0.95). Δ_strength
material power is modest (0.18 at true ≈ 12pp; 0.55 at ≈ 21pp) —
it is a modifier, not a classification gate. Equivalence
(±15pp) power is limited (e.g. 0.65 for Δ_enum = 0); equivalence
is therefore reported as a strength qualifier, not required for
classification. N=360 was rejected on these numbers.

## 6. Classification (exact, fixed now)

Sign-status per contrast: POS-MATERIAL (≥ +20pp, Holm p < 0.05),
NEG-MATERIAL (≤ −20pp, Holm p < 0.05), SMALL (below materiality;
equivalence status reported separately).

Given gate pass and manipulation pass:

| Δ_enum | D_enumerate | Classification |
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
+STRENGTH-SENSITIVE (Δ_strength POS-MATERIAL),
+STRENGTH-REVERSED (NEG-MATERIAL), +STRENGTH-INSENSITIVE
(negligible, 90% CI in ±15pp), else +STRENGTH-UNRESOLVED.

Verdicts: **PASS** = mechanism classified (INTEGRATION-DOMINANT,
PARTIAL-INTEGRATION-RESIDUAL-PRIOR, INTEGRATION-OVERSHOOT,
PRIOR-DOMINANT, ENUMERATION-BACKFIRES). **FAIL** =
NON-REPLICATION. **INCONCLUSIVE** = all other outcomes, binding
constraint named in the report.

What each outcome teaches:
- INTEGRATION-DOMINANT: the skin effect operates during evidence
  integration; forcing explicit chain enumeration removes the
  material gap. Mitigation direction: structured evidence
  enumeration before decision. (Residual may still be nonzero
  below 20pp; equivalence qualifier states how strongly.)
- PRIOR-DOMINANT: framing sets a decision prior that enumeration
  does not materially move; the model can enumerate chains and
  still answer against them (dissociation rate quantifies this).
  Mitigation must target framing/prior, not reasoning scaffolding.
- PARTIAL: both mechanisms; enumeration helps materially but a
  material prior remains. Effect sizes bound each component.
- INTEGRATION-OVERSHOOT / ENUMERATION-BACKFIRES: enumeration
  interacts with framing in the opposite direction — new
  phenomenon, requires its own follow-up design; no silent
  reinterpretation.
- +STRENGTH-SENSITIVE: independent of enumeration, more
  independent supporting/breaking chains shrink the gap —
  evidence quantity is weighted, at least partially.
  +STRENGTH-INSENSITIVE/UNRESOLVED: no such license.
- NON-REPLICATION: the Exp15/16 effect does not reproduce on this
  graph family (k-chain graphs differ from Exp13-style diagnostic
  graphs); mechanism claims stop, graph-family difference becomes
  the object of study. This does not overturn Exp15/16 on their
  own sets.
- INCONCLUSIVE-SPLIT: gate passed but both Δ_enum and residual
  are individually below materiality (e.g. ~15 + ~15pp) — the
  design cannot assign dominance; report estimates, do not force
  a label.

Under every outcome: multi-agent/routing remain NO-GO; no
single-component lexical claim (Exp16 CONFIGURAL stands); the
Exp17 set is seen after execution — no tuning on it.

## 7. Dataset integrity (verified at build, GATE_REPORT.md)

- Blinded `tasks_blinded.jsonl` sha256
  `9b6a6c4dc353f36580af7b4ab213b5eb657008cf598caab982b74e188d2e8f0f`;
  key `1e9ffd8f…`, IR `7d3c6c65…`, skin tables `c37c2d22…`
  (full hashes in dataset/dataset_manifest.json).
  Prompt hash `2c1dd041…` (exp17/prompts.py).
- Leakage audit (observable features, fit half the graphs /
  evaluate other half, per skin×instruction cell): max heuristic
  **53.82%** ≤ 55% gate. MI vs label: skin 0, instruction 0,
  k 0, hops 0 bits.
- Overlap vs Exp12 (1,080 rows), Exp14 (864), Exp15 (2,304),
  Exp16 (3,072): **zero** fact-text overlap, zero instance-name
  overlap, zero question+facts blob overlap against each
  (dataset/overlap_audit.json). Fresh instance prefixes
  (chemical elements), disjoint from all prior pools.
- Ground truth re-verified independently from IR (reachability,
  negation/entity/fact budgets, k chains); rendered polarity
  matches holds in all 3,456 rows; deterministic rebuild identical;
  skin tables byte-equal to Exp15 source; system prompt and
  answer-only format byte-equal to Exp16.
- Labels/key/IR never leave the local machine; Kaggle package
  contains blinded rows + code + docs only (verified by
  scripts/validate_build.py).

## 8. Analysis code

exp17/analysis.py implements §4–§6 exactly (frozen at build;
hash in EXP17_EXECUTION_MANIFEST.json). Headline numbers must be
recomputed independently from raw predictions + locked key before
reporting (Exp15/16 practice). Mock/synthetic runs are pipeline
checks only, never evidence.

## 9. Human QA status

Smallest-valid pilot built: pilot/qa_items.md, 18 items
(3 pilot graphs, disjoint seed and name pool, never in test set
× 3 skins × 2 instructions), qa_sheet.csv, qa_key.locked.json
(offline only). **Not completed at freeze.** If it is not
completed before execution, that is a recorded limitation on
interpretation (enumerate-instruction comprehensibility and
mixed-skin wording not human-validated), exactly as Exp16 —
not a gate passed, and automated checks (template polarity,
render determinism, mock parse) are not a substitute claim.
Pass criteria if run: rater answer accuracy ≥ 17/18 and no
enumerate item marked instruction-unclear by the rater; failure
returns the design for revision and re-preregistration, not
quiet template patching.

## 10. Freeze rules

Dataset, skin tables, prompts, runner, analysis and this
classification are frozen and hashed at build gate, before any
GPU run. No threshold, template, label or prompt changes after
seeing results. Any deviation during execution (interruptions,
environment substitutions) is recorded in the run report, not
absorbed silently.
