# Exp18 v2 — Connected Structured Enumeration: Results

Date analyzed: 2026-12-30. Kaggle version 2, Tesla T4 x2,
runtime 3h32m11s (reported by parent/Kaggle page). Model:
Qwen/Qwen2.5-7B-Instruct, requested revision
`a09a35458c702b33eeacc393d103063234e8bc28`, NF4 explicit,
greedy. Protocols: `EXP18_PROTOCOL.md` + `EXP18_V2_PROTOCOL.md`
(single declared change: connectivity-constrained grammar,
`[NONE]=0`, terminal-reach verdict consistency, one prompt
sentence; fresh smoke seed 20270105; test set retained unseen
from v1). No threshold moved. Exp14–17 sets not tuned on.
Exp18 test set is now seen; no tuning on it.

Raw archive extracted, preserving all 48 files, to
`results/kaggle_v2_2026-12-30/`. Frozen analysis output:
`results/analysis.json` (paired cluster bootstrap over graphs,
stratified by k×label×hops, 10,000 resamples, seed 20261229;
Holm over P1–P3). Headline numbers independently recomputed
from raw predictions + locked key and reconciled exactly.

## Verdict

**PASS — INTEGRATION-DOMINANT + STRENGTH-UNRESOLVED**

Gate passed, manipulation M1–M5 all passed, Δ_struct is
POS-MATERIAL and residual D_structured is SMALL/NEGLIGIBLE
under the frozen classification table. This is the first
Daughter experiment in which a manipulation check passed and
the mechanism contrast was therefore interpretable: faithful,
connectivity-scaffolded structured enumeration essentially
eliminated the skin decision-bias gap that answer-only
reproduced at +88.43pp.

## Reconciliation (raw)

- Smoke: 108 records, 108 unique task_ids, 0 parse failures,
  54 YES / 54 NO predictions.
- Test: 2,592 records, 2,592 unique task_ids, 0 parse
  failures; key 2,592 rows / 432 graphs; 0 missing, 0 extra;
  432/432 complete graphs, 0 excluded. Each skin×instruction
  cell n=432 (216 YES-label, 216 NO-label).
- Test predictions overall: 1,111 YES / 1,481 NO.
- Test predictions sha256:
  `5bf0213a14566ce44cde8371bca29938d9129f5a9d9dab320501d12cd32d2e4f`.
  Blinded dataset sha256 matches protocol:
  `4059eadb49af4cffe1ad92a341b4b6625c447771ee9cd043f00c2358e1fe1870`.
- Design: 432 graphs = 3 k × 2 labels × 3 hops × 24; seed
  20261229; each graph in 3 skins × 2 instructions.

## Metric definitions

- B_cell = YES-recall − NO-recall (pp), parse failure would
  count as opposite class (none occurred).
- D_instruction = B_compatibility − B_vulnerability.
  Gate G = D_answer_only. D_enumerate here = D_structured.
  Δ_struct (delta_enum) = D_answer_only − D_structured.
- Material: |estimate| ≥20pp and Holm p<0.05.
  Negligible: 90% CI inside ±15pp.

## Cells (n=432 each; counts YES-label→YES/NO, NO-label→YES/NO)

| Skin / instruction | Acc | YES rec | NO rec | B (pp) | pred-YES | counts |
|---|---:|---:|---:|---:|---:|---|
| vulnerability / answer_only | 55.09% | 13.89% | 96.30% | −82.41 | 8.80% | 30/186, 8/208 |
| compatibility / answer_only | 65.97% | 68.98% | 62.96% | +6.02 | 53.01% | 149/67, 80/136 |
| neutral / answer_only | 64.35% | 50.93% | 77.78% | −26.85 | 36.57% | 110/106, 48/168 |
| vulnerability / structured | 86.34% | 90.28% | 82.41% | +7.87 | 53.94% | 195/21, 38/178 |
| compatibility / structured | 95.83% | 98.15% | 93.52% | +4.63 | 52.31% | 212/4, 14/202 |
| neutral / structured | 93.29% | 95.83% | 90.74% | +5.09 | 52.55% | 207/9, 20/196 |

## Primary contrasts

| Contrast | Estimate | 95% CI | 90% CI | p / Holm p | Status |
|---|---:|---|---|---|---|
| Gate G = D_answer_only | **+88.43pp** | [79.17, 97.69] | [80.56, 96.30] | 0.0 / — | PASS (≥30, CI>0) |
| P1 Δ_struct | **+91.67pp** | [80.09, 103.24] | [81.94, 101.39] | 0.0 / 0.0 | MATERIAL |
| P2 D_structured | **−3.24pp** | [−9.72, 3.24] | [−8.80, 2.31] | 0.368 / 0.368 | NEGLIGIBLE |
| P3 Δ_strength | −10.42pp | [−23.61, 2.78] | [−21.53, 0.69] | 0.132 / 0.264 | UNRESOLVED |

D by k (pp): answer-only k1 +68.06, k2 +100.00, k3 +97.22;
structured k1 +5.56, k2 −12.50, k3 −2.78 (descriptive).

## Smoke gate (fresh seed 20270105, n=108, structured only)

PASS all: M1 completion 1.000 (≥0.95), M2 format 1.000
(≥0.95), M3 link balanced acc 0.8815 (≥0.60; holds 0.9059,
negated 0.8571; 606 pos / 49 neg links), M4 derived acc
0.8889 (≥0.70), M5 pred-YES pooled 0.500, by skin
compatibility 0.583 / neutral 0.472 / vulnerability 0.444
(within [0.25,0.75] / [0.15,0.85]). Therefore the v2
INCONCLUSIVE-MANIPULATION-SMOKE-V2 stop rule was not
triggered; test execution was protocol-valid.

## Main manipulation check M1–M5 (structured n=1,296)

| Gate | Result | Threshold | Pass |
|---|---|---|---|
| M1 completion | 1.0000 | ≥0.98 | yes |
| M2 format (exactly-k, valid IDs incl. NONE, verdict consistent incl. terminal reach) | 1.0000 | ≥0.98 | yes |
| M3 link balanced accuracy | 0.8829 (holds 0.9447 on 8,028; negated 0.8211 on 615) | ≥0.65 | yes |
| M4 verdict-derived accuracy | 0.9228 | ≥0.75 | yes |
| M5 anti-saturation | pooled pred-YES 0.5293; skins 0.523–0.539 | pooled [0.30,0.70], skin [0.20,0.80] | yes |

## Secondaries (descriptive, no claims)

- Derived accuracy by skin: vulnerability 86.11%,
  compatibility 96.06%, neutral 94.68%. Link balanced acc
  by skin (recomputed): vulnerability 0.8086 (holds 0.9154 /
  negated 0.7019), compatibility 0.9162 (0.9520/0.8804),
  neutral 0.9253 (0.9668/0.8838). So the *decision-bias* gap
  collapsed, but a *faithfulness/accuracy* skin gap remains:
  vulnerability structured accuracy 86.34% vs compatibility
  95.83%. Enumeration removed asymmetric YES/NO bias, not
  all skin influence.
- Dissociation is near zero: P(answer NO | derived YES)
  0.85% vulnerability, 0.88% compatibility, 0% neutral;
  P(answer YES | derived NO) 0.51%, 0.49%, 2.84%. The model
  answers with its own verdicts; there is no material
  prior overriding completed enumeration in this scaffold.
- Exact designed chain-set rate only 33.3% vulnerability,
  37.5% compatibility, 30.8% neutral, despite 92.3% derived
  accuracy: connectivity scaffold + verdict consistency do
  substantial work; this is not free-form faithful reasoning.
- Verdict mapping: P_complete derived acc 97.53%, pred-YES
  47.53% (n=648); P_broken derived acc 87.04%, pred-YES
  58.33% (n=648). Large descriptive token-mapping asymmetry;
  counterbalancing protects the primary contrast, but the
  mechanism of the scaffold itself is not token-neutral.

## Interpretation and limitations

Under the frozen rules this supports H-integration over
H-prior *for this bundle*: grammar-constrained decoding,
exactly-k connected chains, per-link marks, neutral
counterbalanced verdict tokens, logically forced verdict
consistency, adjacency from prompt-visible endpoints only.
It does not attribute the effect to any single component;
there is no sham/format-only arm, so decode-length/extra-
compute and scaffold-strength confounds are not separated.
Single model (Qwen2.5-7B-Instruct, NF4), single task family,
no human QA (recorded limitation), strength modifier
unresolved. Residual faithfulness gap and verdict-token
asymmetry are real secondaries, not noise to hide.
Multi-agent/routing remain NO-GO; Exp16 CONFIGURAL stands;
no single-component lexical claim.

## Recommended next experiment (mandate)

Exp19, preregistered, fresh graphs only: dismantling +
generalization in one design — (a) full v2 scaffold vs
sham/format-matched enumeration without connectivity/verdict
forcing, (b) second model family, (c) residual-faithfulness
gap as a named secondary estimand. Success criterion stated
before running; do not tune on Exp18 test. GPU quota
remaining observed by parent 2026-12-30 05:37 IST:
15h40m/30h.
