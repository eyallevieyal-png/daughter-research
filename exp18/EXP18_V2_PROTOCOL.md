# Exp18 v2 — Connected Enumeration (new protocol version, 2026-12-29)

## Why v2 exists
Exp18 v1 smoke gate FAILED (INCONCLUSIVE-MANIPULATION-SMOKE,
preserved in ../experiment_18_structured_enumeration/results/).
M1/M2/M3 passed (completion 1.0, format 1.0, link balanced acc
0.905); M4 derived acc 0.546 < 0.70 and M5 pred-YES pooled
0.796 > 0.75 (neutral 0.917 > 0.85) failed.
Diagnosis from the 108 smoke predictions: the v1 grammar allowed
ANY fact ID in any link slot. The model filled chains with
true-but-irrelevant facts and marked 756/800 links =1, so a
"complete" verdict was produced in 79% of rows regardless of
label (derived YES: missing 74%, negated 74%, none 83%).
Link marking was faithful; chain construction was unconstrained,
so the derived verdict measured nothing. This is a scaffold
design flaw, not evidence about enumeration or skin.

## Single change vs v1
Grammar enforces CONNECTED chains: first link must start at the
start entity, each next link starts where the previous ends;
[NONE]=0 fills a missing link (then only NONE). Verdict complete
iff max_links, all marks =1, AND last link ends at the terminal.
Adjacency (fact_id -> [a_entity, b_entity], start, terminal) is
prompt-visible entity information only — no holds, no label —
shipped as scaffold_adjacency.json and declared here.
Prompt gains one connectivity/NONE sentence. Everything else
unchanged: skins, k, hops, verdict P/Q counterbalancing, gate
G >= +30pp, M1-M5 thresholds (smoke and main), analysis,
classification. No threshold moved.

## Data
Test set retained from v1 (432 graphs, 2592 rows): no test row
ever ran (Phase E/F never executed), documented in v1
SMOKE_FAILURE_2026-12-29.md before any test run.
Smoke set FRESH: seed 20270105 (v1 smoke seed 20261230 seen and
discarded), 36 graphs / 108 rows, structured arm only.
Interpretation note: v2 enumeration is connectivity-scaffolded;
a PASS/FAIL speaks to faithful enumeration under that scaffold,
declared, not to free enumeration (Exp17, failed) or v1
(unconstrained slots, failed smoke).

## Execution
Same as v1: Kaggle private, T4 only, APPROVED guard, smoke gate
blocks test. Smoke FAIL in v2 = stop, report
INCONCLUSIVE-MANIPULATION-SMOKE-V2, no patch-rerun.
