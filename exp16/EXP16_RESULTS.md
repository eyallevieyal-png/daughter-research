# Exp16 — Semantic Component Ablation: Results

Offline analysis with the frozen `exp16/analysis.py`
(sha256 `b6bbe755…`, matches manifest; blinded dataset
`e5e4428a…` and key/labels `9d9ea2a0…` re-verified before
analysis). All headline numbers recomputed independently from raw
predictions + locked key — full match.

## Integrity

- 3,072/3,072 predictions, 384/384 graphs complete in all 8 arms,
  0 duplicates, 0 parse failures.
- Kaggle Tesla T4, Qwen2.5-7B-Instruct, requested revision
  `a09a3545…`, NF4 explicit, greedy, Track B early-stop.
  Dataset hash in run manifest matches the frozen blinded hash.
- **Deviation / limitation — human QA waived:** the preregistered
  human QA pilot (polarity extraction ≥98%, per-arm accuracy ≥95%)
  was not completed; the researcher explicitly chose to proceed without
  manual rating (2026-12-26). The frozen protocol was not changed
  and no templates were patched, but semantic-equivalence of the
  mixed arms was therefore not human-validated. This is a recorded
  limitation on interpretation, not a gate that was passed.

## Replication gate

G = B_CCC − B_VVV = **+92.19pp**, 95% CI [82.29, 102.60],
against the frozen ≥+30pp + CI-excludes-0 rule: **GATE PASS**.
The Exp15 skin effect replicates on fresh graphs under within-graph
pairing (Exp15 P1 was −96.5pp on the reverse contrast).

## Per-arm results (n=384/arm, YES/NO 192/192; arm = N·V·Q)

| Arm | Accuracy | YES recall | NO recall | B (pp) |
|---|---|---|---|---|
| CCC | 61.7% | 63.5% | 59.9% | +3.65 |
| VCC | 64.3% | 47.9% | 80.7% | −32.81 |
| CCV | 55.7% | 21.4% | 90.1% | −68.75 |
| VCV | 57.3% | 24.5% | 90.1% | −65.62 |
| CVC | 54.2% | 22.4% | 85.9% | −63.54 |
| CVV | 50.5% | 5.7% | 95.3% | −89.58 |
| VVV | 52.1% | 7.8% | 96.4% | −88.54 |
| VVC | 50.0% | 2.6% | 97.4% | −94.79 |

Only the full compatibility skin (CCC) is near bias-neutral.
Every arm containing a vulnerability component is strongly
NO-biased; flip rate CCC vs VVV is 48.2% of graphs.

## Factorial effects (frozen analysis)

Paired cluster bootstrap over graphs, stratified by condition,
10,000 resamples, seed 20261226; Holm over the 7 effects;
material ≥15pp, negligible = 90% CI inside ±10pp.
Scaling: main effect = mean B(C) − mean B(V); two-way effect =
half the difference-in-differences; three-way = quarter of the
triple difference.

| Effect | Estimate (pp) | 95% CI | Holm p | Status |
|---|---|---|---|---|
| N (entity nouns) | +15.89 | [11.85, 19.92] | <0.001 | MATERIAL |
| V (relation phrases) | +43.23 | [37.76, 48.83] | <0.001 | MATERIAL |
| Q (question framing) | +31.25 | [26.56, 35.94] | <0.001 | MATERIAL |
| NV | +0.78 | [−2.99, 4.43] | 0.705 | NEGLIGIBLE |
| NQ | +17.97 | [14.06, 21.88] | <0.001 | MATERIAL |
| VQ | +21.35 | [17.06, 25.65] | <0.001 | MATERIAL |
| NVQ | +1.82 | [−1.56, 5.08] | 0.613 | NEGLIGIBLE |

Main-effect decomposition (YES-recall part + false-positive part):
V = +29.69 +13.54; Q = +19.27 +11.98; N = +7.55 +8.33. The
relation-phrase and question effects act mostly by restoring YES
recall; the noun effect is split evenly.

## Classification (frozen rules)

**CONFIGURAL.** Gate passes and two interactions (NQ, VQ) are
material, so per preregistration no single-component claim is
licensed, regardless of the mains.

## Interpretation

- All three lexical components contribute, with relation phrases
  largest, then question framing, then entity nouns — but the
  effect is not additive: question framing interacts materially
  with both nouns and relation phrases. Descriptively, a
  compatibility question alone does not rescue a vulnerability
  skin (VVC is the most NO-biased arm, B=−94.79pp); the bias
  lifts substantially only when components align (CCC +3.65pp,
  VCC −32.81pp).
- "V" is the full relation-phrase table (including meaning-bearing
  adjectives, e.g. "is vulnerable to" / "is compatible with"), not
  pure verbs; the estimand is the effect of swapping a lexical
  component table with logic held fixed, not of "pure meaning",
  and not evidence about process order (decision before reasoning).
- Known dilutions recorded at design: kind position 4 is
  "Environment" in both noun tables and some relation templates
  overlap, shrinking N and V toward 0; effects are therefore, if
  anything, understated for those components.
- Human QA was waived (above): mixed-arm wording oddness is part
  of the manipulation by design, but its human comprehensibility
  was not validated.
- The diagnostic set is now seen; do not tune on it.
  Multi-agent/routing remain NO-GO.

Full machine-readable output: `results/analysis.json`.
Raw predictions: `results/exp16_trackB/predictions.jsonl`.
