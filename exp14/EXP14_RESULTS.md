# Experiment 14 — Diagnostic results (offline analysis, 2026-12-26)

Frozen analysis (`scripts/analyze.py` / `exp14/analysis.py`) run offline
against locked labels after Kaggle execution. No thresholds, prompts,
samples or scoring changed. Headline numbers independently recomputed
from raw predictions + locked labels and reconciled exactly.

## Integrity

- Source: `results.zip` downloaded 2026-12-26 (two downloads, byte-identical
  prediction files; Track B sha256 `19c91727...`, Track D `97e936c3...`).
- 864/864 predictions per track, unique task_ids, exact match to blinded
  set, no duplicates/missing/extra. Parse failures: 0.
- Dataset hash in both run manifests = frozen blinded `dea6b422...`;
  labels `7b7a9801...` and full metadata `58cbb897...` verified against
  manifest, never in the Kaggle package.
- Model Qwen2.5-7B-Instruct @ requested revision `a09a3545...`, NF4
  explicit, Tesla T4, greedy, prompt_hash `aba212a5...` (resolved_revision
  recorded as null by the runner — requested revision is what is logged).
- Smoke (first 20 blinded rows): B vs D agreement 20/20, gate passed.
- B vs D full agreement: 864/864 (100%). Early-stop equivalence replicates.

## Overall (Track B = Track D predictions)

- Accuracy 491/864 = 56.8% [Wilson 53.5, 60.1]
- YES recall 127/432 = 29.4%; NO recall 364/432 = 84.3%
- Predicted NO 669/864 (77.4%) on a 50/50 set — strong NO bias on this
  diagnostic distribution. This is a diagnostic set, not a capability
  gate; 56.8% is not comparable to Exp12 test 70.2%.

## Per condition (n=108 each)

| Condition | Correct | Accuracy |
|---|---|---|
| Y1 clean YES | 31 | 28.7% |
| Y2 YES + negative distractors | 32 | 29.6% |
| Y3 YES competing broken path | 29 | 26.9% |
| Y4 YES complete decoy | 35 | 32.4% |
| N1 NO missing edge | 96 | 88.9% |
| N2 NO contradictory edge | 95 | 88.0% |
| N3 NO competing complete alt | 90 | 83.3% |
| N4 NO local-true non-entailing | 83 | 76.9% |

All four YES conditions sit at 27–32%; all four NO conditions at
77–89%. The dominant effect is answer-class, not condition structure.

## Primary contrasts C1–C6 (Holm over six, frozen decision rule)

| Contrast | Diff | 95% CI | Fisher p | Holm p | Verdict |
|---|---|---|---|---|---|
| C1 N1−N2 missing vs contradictory | +0.9pp | [−7.9, +9.7] | 1.0 | 1.0 | inconclusive |
| C2 Y3−N3 competing asymmetry | −56.5pp | [−66.0, −44.3] | 2.7e-17 | 1.6e-16 | asymmetry supported |
| C3 pooled competing − pooled Y1/N2 | −3.2pp | [−12.5, +6.1] | 0.56 | 1.0 | inconclusive |
| C4 Y1−Y2 negative distractors | −0.9pp | [−12.9, +11.1] | 1.0 | 1.0 | inconclusive |
| C5 Y1−Y4 complete decoy | −3.7pp | [−15.8, +8.5] | 0.66 | 1.0 | inconclusive |
| C6 family×answer interaction (vuln−comp) | −81.3pp | bootstrap [−93.8, −68.8] | perm 1.0e-4 | 5.0e-4 | supported |

## Family x answer recall (n=144/cell)

- vulnerability: YES 9.0% (13/144), NO 97.9% (141/144)
- access: YES 23.6% (34/144), NO 91.7% (132/144)
- compatibility: YES 55.6% (80/144), NO 63.2% (91/144)

## Secondary (descriptive)

- Exact-evidence contradiction (Track D): 31/373 errors = 8.3%
  (3.6% overall), below the preregistered 10%-of-errors materiality
  line; Exp12 validation was 19.1% (descriptive comparison only).
  Exact evidence cited on only 59/864 (6.8%); evidence precision
  mean 0.668, recall mean 0.515. Citations are post-hoc (answer-first).
- Calibration (Track B): ECE 0.308, Brier 0.342, AUC confidence→correct
  0.608, AUC p(YES)→truth 0.658. Confidence remains badly overconfident
  (bin 0.99–1.0: mean conf 0.997, accuracy 71.9%, n=203).
- Latency median: B 1.31s, D 2.85s (T4).
- Hops accuracy: 3-hop 61.1%, 4-hop 55.9%, 5-hop 53.5%.

## Interpretation (per preregistered tree)

- C6 supported, huge: the family prior replicates on a label-balanced
  set. Vulnerability YES is nearly never accepted (9.0%) while
  vulnerability NO is near-ceiling (97.9%); compatibility is roughly
  symmetric. Next discriminator remains the isomorphic-renaming design
  (separate approval; design only).
- C1 inconclusive with N1 at 88.9%: no evidence of missing-edge
  blindness — absence is detected about as well as explicit negation
  here. Inconclusive is not equivalence (CI ±~9pp), but the point
  estimate is ~0 in the opposite direction to prediction.
- C2 asymmetry supported but C3 inconclusive: the Y3-vs-N3 gap mirrors
  the global YES/NO recall gap; pooled competing-path load does not
  measurably hurt beyond baseline conditions. Same-start binding
  failure is not established by this design.
- C4/C5 inconclusive, point estimates slightly negative: negative
  distractors and complete decoys do not measurably suppress YES
  relative to clean YES — because clean YES is already at 28.7%.
  A floor effect cannot be excluded.
- Exact-evidence contradiction (8.3% of errors) is below the material
  line, but exact citation is rare (6.8%), so this signature has
  limited reach here.
- Multi-agent/routing remain NO-GO. No claim of genuine evidence-chain
  reasoning. The diagnostic set is now seen; no tuning on it.
