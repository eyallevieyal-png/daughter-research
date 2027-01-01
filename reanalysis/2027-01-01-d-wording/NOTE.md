# D wording note (2027-01-01, post hoc, seen data, no new compute)

1. D is twice the compatibility-minus-vulnerability YES-rate gap under balanced labels. It is an operational gap, not a pure measure of response bias, and it shrinks mechanically as errors vanish.
2. Supported in Exp19 Stage 1 (Qwen): the connected scaffold bundle improves accuracy and AUC over the sham, and D becomes small (+3.70pp, NEGLIGIBLE under the frozen rule).
3. At the sham's error direction, A1's error counts alone give D of about +6.4pp. P1 therefore does not separate bias removal from accuracy gain.
4. On the criterion scale the skin gap is reduced relative to the sham but not eliminated (-0.46 [-0.75, -0.23]). The two scales give different shares; neither is a headline.
5. Read "removed asymmetric YES/NO bias" (Exp18), "normalizes criterion" and "discrimination, not tendency" (2026-12-30 reanalysis) with these limits. The original files are unchanged.
6. INTEGRATION-CONNECTIVITY, P1, P2, INTEGRATION-DOMINANT and Stage 2 INCONCLUSIVE-GATE are unchanged.
7. A bootstrap of R was proposed and withdrawn before any run, because its positive branch was misworded and its expected CI was too wide to decide.

Verification (Muse, 2027-01-01): R split recomputed from published cells (compatibility -0.40pp, vulnerability +3.08pp, R +2.69pp). Criterion intervals checked against committed reanalysis.json: Exp19 A2 compat-vuln -1.068 [-1.269,-0.883]; A1 -0.458 [-0.748,-0.226]; Exp18 structured -0.089 [-0.370,+0.149]; A1-A2 compatibility +0.571 [+0.257,+0.871], vulnerability -0.039 [-0.234,+0.153]. All match the debate-39 figures at stated rounding. Not recomputed from raw in this note.
