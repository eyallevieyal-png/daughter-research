# Experiment 19 — Dismantling + Generalization (PROTOCOL DRAFT, design only)

Status: DRAFT 2026-12-30, not frozen, no GPU run, no data generated.
Freeze requires: build + tests + leakage audit + hash manifest, before any
Exp19 output exists. Exp18 test set is SEEN — no tuning on it; Exp18 numbers
below are used only for power/design, disclosed. Exp14–17 sets likewise.
Multi-agent/routing remain NO-GO. No human QA (recorded limitation, as Exp16/18).

## 1. Question
Exp18 v2 PASS (INTEGRATION-DOMINANT): full scaffold bundle collapsed
D from +88.43pp (answer-only) to −3.24pp (structured), Δ_struct +91.67pp.
The bundle confounds: connectivity grammar, exactly-k chains, per-link
marks, neutral verdict tokens, forced verdict consistency, extra decode
compute/length. Exp19 asks: **which components are necessary**, does it
**generalize to a second model family**, what is the **residual fidelity
gap**, and can **strength (k)** be resolved?

## 2. Design (staged, fresh graphs only)
Fresh graphs, seed declared at freeze (proposed 20270110), zero overlap by
graph hash with Exp12/14/15/16/17/18 (verified programmatically).
Strata as Exp18: k∈{1,2,3} × label{YES,NO} × hops{2,3,4}, balanced.
Skins: vulnerability / compatibility / neutral (same construction as Exp15–18).

Instruction arms (within-graph, all skins):
- **A0 answer-only** (Exp18 replication arm).
- **A1 full scaffold** (Exp18 v2 exactly: connected grammar, [NONE]=0,
  link marks, P/Q counterbalanced, forced verdict consistency).
- **A2 sham enumeration**: format/length-matched to A1 — exactly-k chains,
  same row format, link marks, P/Q verdict tokens, same prompt length
  (±5% tokens) — but grammar allows ANY fact ID in any slot (no
  connectivity, no endpoint constraint) and verdict is FREE (not forced
  consistent with chains/terminal reach). A2 isolates
  connectivity+verdict-forcing from format/compute/length.

Stage 1 (dismantling, Qwen2.5-7B-Instruct NF4, same revision as Exp18):
432 graphs × 3 skins × 3 arms = 3,888 rows.
Stage 2 (generalization, second family — Mistral-7B-Instruct-v0.3, NF4,
greedy; declared fallback if unavailable: Llama-3.1-8B-Instruct, decision
recorded before any Stage-2 output): same 432 graphs × 3 skins ×
{A0, A1} = 2,592 rows. Stage 2 graphs are fresh w.r.t. that model; reuse
across models is by design (paired), disclosed.
Stage 2 runs only if Stage 1 manipulation gates pass (else stop, §6).

## 3. Estimands and frozen-threshold proposal
B_cell = YES-recall − NO-recall; D_arm = B_compat − B_vuln (pp).
Paired cluster bootstrap over graphs, stratified k×label×hops, 10,000
resamples, seed fixed at freeze; Holm over P1–P3. Material: |est|≥20pp
and Holm p<0.05. Negligible: 90% CI inside ±15pp (as Exp18).

- Gate G = D_A0 ≥ +30pp, CI>0 (skin effect present; else INCONCLUSIVE-GATE).
- **P1 (necessity)**: Δ_sham = D_A2 − D_A1. Connectivity/forcing necessary
  iff Δ_sham MATERIAL positive. If D_A2 negligible and Δ_sham negligible →
  format/compute suffices; bundle claim downgraded accordingly.
- **P2 (residual)**: D_A1 negligible (replication of Exp18 P2 on fresh graphs).
- **P3 (generalization)**: Δ_struct,Mistral = D_A0 − D_A1 MATERIAL positive
  and D_A1,Mistral negligible.
- **Secondary S1 residual fidelity gap (declared estimand, not descriptive)**:
  derived-accuracy gap compat−vuln under A1 (Exp18: +9.95pp) and link
  balanced-accuracy gap (Exp18: +10.76pp), each with bootstrap CI;
  material iff CI excludes 0 and estimate ≥5pp. Reported regardless of P1–P3.
- **Secondary S2 strength resolution**: Δ_strength = Δ_struct(k=3) −
  Δ_struct(k=1), pooled across stages/models if P3 passes, else Stage 1
  only. Resolution criterion predeclared as PRECISION, not significance:
  95% CI half-width ≤10pp, plus equivalence test at ±20pp bound (90% CI
  inside). Exp18: −10.42pp, 95% CI half-width ≈13.2pp at n=432 — a ±15pp
  equivalence claim at true −10pp would need ~4× n and is NOT promised.
  If precision criterion unmet: STRENGTH-UNRESOLVED stands, stated plainly.
- Secondaries: neutral-skin B per arm, dissociation rate, verdict-token
  (P_complete/P_broken) asymmetry, exact chain-set rate, accuracy per cell.

Classification table (frozen at build): INTEGRATION-CONNECTIVITY (P1
material + P2 negligible), FORMAT-SUFFICIENT (D_A2 negligible), PARTIAL
(P1 material but D_A1 not negligible), GENERALIZES / FAMILY-SPECIFIC (P3),
each combinable with FIDELITY-GAP-PERSISTS (S1) and STRENGTH resolved/
unresolved (S2). No single-component lexical claim (Exp16 CONFIGURAL stands).

## 4. Manipulation gates (per structured arm A1/A2, smoke first)
Fresh smoke set (seed declared at freeze, structured arms only, n=108/arm):
blocking. Main-run gates, thresholds as Exp18 M1–M5 unless noted:
M1 completion ≥0.98; M2 format ≥0.98 (A2: exactly-k valid IDs, free verdict
parseable); M3 link balanced acc ≥0.65 (A1; A2 reported, gate ≥0.55 —
sham links unconstrained, lower bar declared now, not post hoc);
M4 derived acc ≥0.75 (A1 only; A2 derived acc reported, ungated — verdict
free by design); M5 pred-YES pooled [0.30,0.70], per-skin [0.20,0.80].
Smoke fail → INCONCLUSIVE-MANIPULATION-SMOKE, stop, new protocol version
only; no patch-rerun on same smoke set.

## 5. Power / sample size (from Exp18 variance, disclosed)
Exp18 at 432 graphs: D_A0 95% CI half-width ≈9.3pp; Δ_struct ≈11.6pp.
Stage 1 same n → P1 detects Δ_sham ≥20pp (material bound) with CI
half-width ~11–13pp: adequate for the declared materiality threshold,
not for small effects — stated, not hidden. S1 gap ~10pp with paired
graphs: SE ≈2–3pp expected, CI will resolve ≥5pp materiality.
S2 pooled (2 models): half-width ≈13.2/√2 ≈9.3pp ≤10pp precision target.
Reducing graphs below 432 breaks S2 precision; increasing breaks GPU budget.

## 6. Stop rules
Smoke fail → stop (§4). Gate G fail → INCONCLUSIVE-GATE, no mechanism claim.
Stage 1 manipulation fail → no Stage 2. Any threshold change after output
seen = new protocol version, fresh graphs. No tuning on Exp18/19 seen sets.

## 7. GPU cost estimate (free Kaggle T4 x2, NF4, greedy)
Exp18 rate: 2,592 rows / 3h32m ≈ 733 rows/h incl. smoke.
Stage 1: 3,888 rows + smoke ≈ 5.5h. Stage 2: 2,592 rows + smoke ≈ 3.8h.
Total ≈ 9.3h, splittable across quota weeks; quota observed 2026-12-30:
15h40m/30h remaining — fits, but Weight-Space smoke (≤0.5h) goes first.
Checkpoint per arm so session timeout loses ≤1 arm.

## 8. Build checklist before freeze
Graph generator reuse from Exp18 v2 (fresh seed), A2 grammar + parser,
adjacency from prompt-visible endpoints only (A1), leakage/overlap audit,
tests (grammar, parser, sham length-matching, verdict-freedom in A2),
analysis script implementing §3 exactly, hash manifest, Kaggle package.
