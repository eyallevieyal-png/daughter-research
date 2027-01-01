# Exp19 Stage 2 closing note (2027-01-01, item A)

Classification unchanged: INCONCLUSIVE-GATE. No new compute, no rerun,
no threshold change. Stage 2 results and the two originals
(analysis_stage2.json, smoke_gate_stage2.json) are on main at 9f7a7eb.

## Raw predictions added in this upload

Byte-for-byte, split by lines into parts (A0: stage2_predictions_A0.part01..part10.jsonl;
A1: stage2_predictions_A1.part01..part26.jsonl, each under 100 KB because
the relay rejects larger uploads with 413); concatenating the parts in
order reproduces the saved file exactly.

- A0 answer-only: 987074 bytes, sha256 cb986a4a9283e65e2c25fbc994d01778fda5af2f1062771e572264b1b71c7e03,
  1296 rows, prediction YES 1099 / NO 197.
- A1 full scaffold: 2507997 bytes, sha256 c62a3017b084d29e92ca85fffe54f8f805e474b60094e734d94e665ccd20a9fd,
  1296 rows, prediction YES 731 / NO 565.

Row check before upload: no gold label, label key, ground-truth or
private-data field in any row (field sets inspected; no such key or
marker present). Rows carry task_id, arm, prediction, generated_text
and timing/enumeration fields only. There is no skin field in the
predictions, so per-skin YES counts cannot be computed from these
files alone; they need the locked key join. The totals match the sums
of the published per-skin cells (A0 334+358+407=1099;
A1 237+229+265=731). Per-skin verification against raw therefore
remains a key-join check, not done here.

## Notebook diff

exp19/STAGE2_NOTEBOOK_DIFF_2027-01-01.txt: saved local notebook
b85a6243... against the frozen/extracted eb3552b2.... The diff is
package-location robustness (search /kaggle/input recursively for the
extracted package, print candidates) plus literal unicode characters
replacing \u escapes in markdown. No arm, prompt, gate or threshold
change is in the diff.

## Remaining stale lines (not edited here, add-only relay)

- STATUS.md (main 9f7a7eb): the Stage 2 paragraph says "the results
  file is not in this repository yet, and PR #3 stays open until it is
  added and reviewed" — stale: results and originals are on main, and
  raw predictions are added by this upload. The relay is add-only and rejected an updated STATUS.md
  (already exists and would change), so STATUS.md itself is not
  edited here; this note supersedes those lines.
- MANIFEST.md line: "STATUS.md (updated: Exp19 v2 Stage 1 PASS,
  Stage 2 open pending pin)" — stale, Stage 2 ran 2026-12-31.
  MANIFEST.md also says raw prediction dumps are excluded; that
  exclusion is superseded for these two files by this closing item.
- PR #3 stays open until Claude checks the raw predictions against
  the published numbers; it is merged only after the agreed review.
