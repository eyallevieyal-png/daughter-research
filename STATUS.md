# Daughter Research — Status (2026-12-30, updated)

Independent research on language generation, representation, and
information diversity. Separate project; not merged with other labs.
Frozen protocols, thresholds never moved after results, development data
never confirmatory, seen test sets never tuned on.

## Latest: Exp19 v2 Stage 1 — PASS (2026-12-30)

**INTEGRATION-CONNECTIVITY + FIDELITY-GAP-PERSISTS + STRENGTH-UNRESOLVED**

Qwen2.5-7B-Instruct (NF4), 432 fresh graphs × 3 skins × 3 arms = 3,888
rows, raw reconciliation exact (1,296/arm, 0 parse failures), independent
recomputation from raw matched the frozen analysis exactly.

- Gate D_A0: **+84.26pp**, 95% CI [74.54, 93.98] — PASS
- P1 Δ_sham (D_A2 − D_A1): **+61.11pp**, 95% CI [48.61, 74.07] — MATERIAL
- P2 residual D_A1: **+3.70pp**, 90% CI [−1.85, 9.26] — NEGLIGIBLE (±15)
- D_A2 (sham enumeration): +64.81pp — MATERIAL
- S1 fidelity gap: +8.80pp — persists
- S2 Δ_strength: +12.50pp, wide CI — UNRESOLVED
- Manipulation checks: PASS

Interpretation, bounded: enumeration format alone (sham) did not remove
the skin gap; the connected scaffold bundle (connectivity grammar +
forced verdict) did. The contrast does not separate connectivity from
verdict-forcing. Single model, no human QA, main set now seen — no
tuning on it.

**Stage 2 is open** (Mistral-7B-Instruct-v0.3 generalization, same graphs,
A0+A1) — permitted by the frozen protocol after the Stage 1 manipulation
PASS, pending pinning the exact Mistral revision before any output. Not
launched yet.

## Earlier results

- **Exp15 (isomorphic renaming):** large skin-dependent decision-bias
  interaction (P1 -96.5pp). **Exp16 (semantic ablation): CONFIGURAL**,
  gate +92.19pp; relation phrases +43.23pp, question framing +31.25pp,
  nouns +15.89pp. Human QA not completed (recorded limitation).
- **Exp17: INCONCLUSIVE-MANIPULATION.** Answer-only gap +94.79pp
  replicated, but enumeration manipulation failed its checks
  (YES bias 85-93%).
- **Exp18 v1:** smoke-gate failure (grammar allowed disconnected chains);
  test set preserved unseen. **Exp18 v2: PASS — INTEGRATION-DOMINANT +
  STRENGTH-UNRESOLVED** (Qwen2.5-7B, 2,592 test rows, raw reconciliation
  exact). Gate +88.43pp; delta_struct +91.67pp MATERIAL; residual
  D_structured -3.24pp NEGLIGIBLE; delta_strength -10.42pp UNRESOLVED;
  manipulation M1-M5 all PASS. Caveats: residual fidelity gap, exact
  chain-set only ~31-38% (scaffold bundle, no sham arm — Exp19 added
  the sham), single model, no human QA. Test set seen — no tuning.
- **Exp19 v1: INCONCLUSIVE-MANIPULATION-SMOKE.** A1 passed M1-M5; A2 sham
  failed M5 only (pred-YES pooled 0.7778 vs 0.75 cap) — a gate on the
  dependent variable itself. Main never ran; no patch-rerun on the seen
  smoke. v2 removed that blocking gate (descriptive only, degenerate-only
  stop), fresh graphs, raw saving fail-closed, then froze and ran.
- Multi-agent / routing directions remain NO-GO.

See `exp19/EXP19_V2_STAGE1_RESULTS.md` for the full audited report and
`SUMMARY_EXP18_EXP19.md` for the combined Exp18/Exp19 summary.
