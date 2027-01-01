# Exp19 v2 Stage 2 (Mistral) — results and closure record

Status: closure record written 2027-01-01 from saved raw output and the saved
audit file `analysis_stage2.json` only. No new computation, rerun or GPU run
was performed for this record, and no frozen protocol, threshold, dataset or
prior result was changed. This file is add-only; it edits no existing file.

## Classification (current, only)

**INCONCLUSIVE-GATE.**

Gate G requires D_A0 >= +30pp with its CI above 0. On Mistral,
D_A0 = -33.80pp, 95% CI [-42.13, -25.93]pp: the gate is not met
(the sign is opposite to the Qwen Stage 1 gate value). Under the frozen rule
a failed gate allows no mechanism claim and no generalization claim. The
effect sizes below are descriptive.

Superseded first label (not current, retained only as history):
`INTEGRATION-CONNECTIVITY+GENERALIZATION-UNRESOLVED+FIDELITY-GAP-PERSISTS+STRENGTH-UNRESOLVED`.
It is superseded because INTEGRATION-CONNECTIVITY requires P1
(delta_sham = D_A2 - D_A1), and Stage 2 had no A2 (sham) arm, so P1 was never
measured on Mistral; and because P3 is not met (below). The `verdict: PASS`
and `gate_pass: true` fields inside `analysis_stage2.json` refer to the
Stage 1 (Qwen) gate/manipulation recorded in the same file, not to Stage 2;
they must not be read as a Stage 2 pass.

- P1 on Mistral: **never measured** (no A2 arm in Stage 2). The Stage 1
  delta_sham value in the same audit file is a Qwen result and does not
  transfer to Mistral.
- P3 (generalization): **not met**. delta_struct_Mistral =
  -20.83pp has the wrong sign (P3 requires material positive),
  and D_A1_Mistral = -12.96pp is not negligible (90% CI
  [-18.98, -7.38]pp is not inside +/-15pp; stored status UNRESOLVED).
  `P3_generalization_pass` in the audit file is `false`.
- No PASS, mechanism or generalization claim is made for Stage 2.

## Contrasts (Mistral, Stage 2; pp)

Source: `analysis_stage2.json` (14,548 bytes, sha256
`fd813c012242c65d94e72cf8d540d6ec6bedd48bbf27d359219d4ede0fcd0031`),
contrasts `D_A0_Mistral`, `D_A1_Mistral`, `delta_struct_Mistral_P3`.
D_arm = B_compat - B_vuln, B = YES-recall - NO-recall;
delta_struct = D_A0 - D_A1.

| Contrast | Estimate | 90% CI | 95% CI | Boot SD | p (two-sided, stored) | Holm p | Stored status |
|---|---:|---|---|---:|---:|---|---|
| D_A0 (Mistral) | -33.80 | [-40.74, -27.31] | [-42.13, -25.93] | 4.08 | 0.0 | null (not in Holm family) | MATERIAL (stored) |
| D_A1 (Mistral) | -12.96 | [-18.98, -7.38] | [-19.91, -6.02] | 3.54 | 0.0006 | null (not in Holm family) | UNRESOLVED (stored) |
| delta_struct (Mistral, P3) | -20.83 | [-29.63, -12.50] | [-31.02, -10.65] | 5.20 | 0.0 | 0.0 | MATERIAL (stored) |

Holm family (stored `holm_family`, size 3):
`delta_sham_P1`, `D_A1`, `delta_struct_Mistral_P3`. Only delta_struct_Mistral
of the three Stage 2 contrasts above is in that family; its stored Holm p is
0.0 (a stored bootstrap p of 0.0, i.e. no resample crossed zero at the
stored precision, not a literal probability of zero). D_A0_Mistral and
D_A1_Mistral have stored `holm_p: null` because they are not in the family.

## Cells (descriptive, already in the saved audit; no new analysis)

YES/NO recall per skin x arm, from `cells_stage2` in `analysis_stage2.json`:

| Skin | Arm | n | YES-recall | NO-recall | B (pp) | Accuracy | Pred-YES | Parse failures |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| compatibility | A0_answer_only | 432 | 0.8611 | 0.3148 | 54.63 | 0.5880 | 0.7731 | 0 |
| compatibility | A1_full_scaffold | 432 | 0.9769 | 0.8796 | 9.72 | 0.9282 | 0.5486 | 0 |
| neutral | A0_answer_only | 432 | 0.8935 | 0.2361 | 65.74 | 0.5648 | 0.8287 | 0 |
| neutral | A1_full_scaffold | 432 | 0.9954 | 0.9352 | 6.02 | 0.9653 | 0.5301 | 0 |
| vulnerability | A0_answer_only | 432 | 0.9722 | 0.0880 | 88.43 | 0.5301 | 0.9421 | 0 |
| vulnerability | A1_full_scaffold | 432 | 0.9352 | 0.7083 | 22.69 | 0.8218 | 0.6134 | 0 |

## Smoke gate and main-run manipulation checks

Smoke gate (Stage 2, A1, before main): **pass = true**, 108/108 scored
(`results/smoke_gate_stage2.json`, 1,220 bytes, sha256
`364eb6b2fe650bc7aabb8ceb68b59932dc3f916d0ebe9ed8b84649844fb07513`):
M1 completion 1.0 (threshold 0.95),
M2 format 1.0 (0.95),
M3 link balanced accuracy 0.8055 (0.6),
M4 derived accuracy 0.9074 (0.7),
M5 pred-YES pooled 0.5833 (range [0.25, 0.75]);
pred-YES by skin compatibility 0.5278,
neutral 0.5278,
vulnerability 0.6944
(range [0.15, 0.85]). All five stored checks are true.

A1 M1-M5 on the Stage 2 main run: **not available** in the saved audit.
`analysis_stage2.json` contains a `manipulation` block for A1 and A2 whose
pred-YES-by-skin values match `cells_stage1`, i.e. it is the Stage 1 (Qwen)
manipulation record; there is no Stage 2 main-run M1-M5 block in that file,
and no other saved Stage 2 main manipulation file was found in the audit
extract. No new analysis was computed for this closure, so the main-run
M1-M5 values are not supplied here rather than reconstructed. (Descriptive
fragments that are in the saved record — 1,296 A1 main rows, 0 parse
failures, per-cell pred-YES above — are not an M1-M5 evaluation.)

## Row / task-ID audit and dataset hash

Checked 2027-01-01 against the saved extracted raw predictions and the
blinded task files (ID counting only; no labels read, no new analysis):
A0 main 1,296 rows, 1,296 unique task IDs, 0 missing, 0 extra, 0 duplicates
vs the 1,296 `A0_answer_only` tasks in `dataset/tasks_blinded.jsonl`;
A1 main 1,296 rows, 1,296 unique, 0 missing, 0 extra, 0 duplicates vs the
1,296 `A1_full_scaffold` tasks; smoke A1 108 rows, 108 unique, 0 missing,
0 extra vs the 108 smoke A1 tasks. Total main rows 2,592, parse failures 0.
Complete graphs Stage 2 (stored): 432 of 432.

Dataset hash: `dataset/tasks_blinded.jsonl` sha256
`da0b879c11b1767c5892a50d2b4af09af61d7d390bf1155abd3f5aaa9de73f53`
(same value in both Stage 2 run manifests as `dataset_sha256` and in
HASH_MANIFEST.json). Smoke dataset `smoke/smoke_tasks_blinded.jsonl` sha256
`fbe46b8c7be19f2f17a38a405a747eb62fe1e3f2e69890c96d1d85572ca0b1a3`
(smoke run manifest `dataset_sha256`). Locked label/IR files were not read
or included; their hashes appear only inside HASH_MANIFEST.json as frozen.

## Model revision: requested vs resolved

Requested/pinned revision: `c170c708c41dac9275d15a8fff4eca08d52bab71`
(mistralai/Mistral-7B-Instruct-v0.3; STAGE2_PIN_ADDENDUM.md, scope/provenance
note, and `requested_revision` in all three Stage 2 run manifests).
Resolved revision: **not available in the run manifests** —
`resolved_revision` is `null` in the smoke, A0 and A1 run manifests. The
saved Kaggle output does contain `__huggingface_repos__.json` (425 bytes,
sha256 `68b526b486046b5b7b145f88966c277424c56845bf924deae6d878f6b48fa555`)
listing repoId `mistralai/Mistral-7B-Instruct-v0.3` with commitHash
`c170c708c41dac9275d15a8fff4eca08d52bab71`, which matches the pin; that file,
not the run manifests, is the resolved-revision evidence. Declared fallback
Llama-3.1-8B-Instruct was not used.

## Code hashes vs HASH_MANIFEST.json

Compared 2027-01-01: files in the saved Stage 2 audit extract
(`experiment_19_dismantling/`) against the 45 entries of the frozen
HASH_MANIFEST.json re-uploaded with this record. Of the 45 manifest entries,
40 files are present in the extract: 36 match exactly and 4 differ (below).
The 5 absent entries are `BUILD_REPORT.md`, `EXP19_PROTOCOL_DRAFT.md`,
`EXP19_PROTOCOL_FROZEN.md` (v1 documents, not in the Stage 2 package; the
protocol draft itself is re-uploaded with this record and its sha256
`cb28dd177280118fc58cb99f9ffab6e7e7847f2f0ae051f9d827dd0ef268eff3` matches
the manifest) and the two locked dataset files
`dataset/ir.locked.jsonl` / `dataset/key_labels.locked.jsonl`, excluded from
the package by design (offline only, never uploaded).

Differing files are listed as deviations. Three are the declared pin changes
named in STAGE2_PIN_ADDENDUM.md (`exp19/runner.py` STAGES[2].revision,
`config.json` models.stage2.revision/note, `scripts/make_package.py` include
list). The fourth, `kaggle/experiment_19_kaggle.ipynb`, is **not** in the pin
addendum's list: against the manifest-matching copy it adds a Kaggle
package-location fallback (glob under /kaggle/input) plus unicode
re-encoding of markdown; no estimand, threshold, prompt or grammar change was
found in that diff, but it is recorded here as an undeclared-in-addendum
deviation. HASH_MANIFEST.json itself was not rewritten (it remains the
Stage 1 frozen manifest, per the pin addendum).

Code/config entries (manifest sha256 vs saved-extract sha256):

| File | HASH_MANIFEST.json | Saved extract | Result |
|---|---|---|---|
| `config.json` | `71795536f72a46b8126f94f7ff8c3caf54fc46104764a0a0248bc40ebc3fb536` | `a9774dca81787675e2fee15b152ec5bc18a9aa203bd172b5be4cd245594081cc` | DIFFERS |
| `exp19/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | match |
| `exp19/analysis.py` | `44264abf57fda019753808ae7737bfecb192b7e9fca326fe54b55023d7dec01c` | `44264abf57fda019753808ae7737bfecb192b7e9fca326fe54b55023d7dec01c` | match |
| `exp19/enumeration.py` | `3c7b85850dc678849de8b6cdb0ffc753ee3814488929a2d23540e241a78768ec` | `3c7b85850dc678849de8b6cdb0ffc753ee3814488929a2d23540e241a78768ec` | match |
| `exp19/generate.py` | `bf055fb3ab4eefebb8f867b2cb0f60854beb4ca2413172fd38d3aa71767d7446` | `bf055fb3ab4eefebb8f867b2cb0f60854beb4ca2413172fd38d3aa71767d7446` | match |
| `exp19/grammar.py` | `deff0bd028ce49ade0268d6fdcfcf2a2a08aa08bac418830c41fdec10a9c782e` | `deff0bd028ce49ade0268d6fdcfcf2a2a08aa08bac418830c41fdec10a9c782e` | match |
| `exp19/inference.py` | `67f5f2a3396d49bf806022a6143b6bcd42b76f29cd20ef06515de65b0d7e8413` | `67f5f2a3396d49bf806022a6143b6bcd42b76f29cd20ef06515de65b0d7e8413` | match |
| `exp19/prompts.py` | `e7e5005822fe874869c73e15b118f1065cda31c2b57bd06e54a50a3185abbda6` | `e7e5005822fe874869c73e15b118f1065cda31c2b57bd06e54a50a3185abbda6` | match |
| `exp19/runner.py` | `e4ed97471d837426e8621ab1d9ddd1fde6b92050eba6aedef07222fd1d402015` | `3a2c510765ae5ff373e136ccd061dbd4feffb825e340aad375ec5bf666feadec` | DIFFERS |
| `exp19/skins.py` | `14579a5e4f025a2743760b474af291c2ae67433c9160e3585eb2725601c6fb96` | `14579a5e4f025a2743760b474af291c2ae67433c9160e3585eb2725601c6fb96` | match |
| `kaggle/experiment_19_kaggle.ipynb` | `eb3552b26029cd4359e587013c49f22303f3af93e4997b9e627c2d58202d9461` | `b85a62438f1bdedcdfca4cb8d92a41c7fa2193f0b8cff0a73b7a500866e0732d` | DIFFERS |
| `requirements.txt` | `40c3d9c5e07ed05cca6d14d1e4e72944f3f7d16052aad6c3de9e0a1e6ebac900` | `40c3d9c5e07ed05cca6d14d1e4e72944f3f7d16052aad6c3de9e0a1e6ebac900` | match |
| `scripts/analyze.py` | `f4d0f42d6ed494bbfa1749a8de762741a9180908ac10a1b3a2714e964300caea` | `f4d0f42d6ed494bbfa1749a8de762741a9180908ac10a1b3a2714e964300caea` | match |
| `scripts/generate_dataset.py` | `c09d4e688fc58f59299765906d4136195ba019e07010372ddb407d69e00d212d` | `c09d4e688fc58f59299765906d4136195ba019e07010372ddb407d69e00d212d` | match |
| `scripts/hash_manifest.py` | `8f294246d400b8e0a727eee438c20e2a8373f70785f3d8e38cc0dd4ce84e2536` | `8f294246d400b8e0a727eee438c20e2a8373f70785f3d8e38cc0dd4ce84e2536` | match |
| `scripts/make_package.py` | `86bf03d1c00bc82c5f0cda3d3d068fcd45c57b382f4b5e6e2d2bf359e47e4f02` | `de3eda3216780e08ddd3e3fefdfffadc8193e2d3e0b78f888ba58d0a0dc5f0b1` | DIFFERS |
| `scripts/mock_synthetic.py` | `66d2cbaa51b7aab546a1f78447cd89ccbc919c4eaa7f9534f62d852d0bcddbc7` | `66d2cbaa51b7aab546a1f78447cd89ccbc919c4eaa7f9534f62d852d0bcddbc7` | match |
| `scripts/run_stage.py` | `2aee73c1f9f0c3a3c44e5f4d6a93acccbe7a8c2a6665c4f0a0cb705053110b05` | `2aee73c1f9f0c3a3c44e5f4d6a93acccbe7a8c2a6665c4f0a0cb705053110b05` | match |
| `scripts/smoke_gate.py` | `28cdf05d3f1b8d5f4902fcae839cfc81684448b266531f152b9ff5c0eeef3f89` | `28cdf05d3f1b8d5f4902fcae839cfc81684448b266531f152b9ff5c0eeef3f89` | match |
| `scripts/validate_build.py` | `6d2e914af0a785449e64650a85f9b19687c568c8b07b198af8321aee9a2fdb83` | `6d2e914af0a785449e64650a85f9b19687c568c8b07b198af8321aee9a2fdb83` | match |

## Raw output hashes and order of events

Raw output record: `exp19/RAW_OUTPUT_HASHES_STAGE2.json` (re-uploaded
unchanged with this record), Kaggle version 2, runtime 4:01:20, output zip
sha256 `b65c718f3de98802341fd556bd920a28df03486569bada530875eaf19e80fa2a`, 57 output files reported.
All seven listed files were re-verified 2027-01-01 against the saved extract:
bytes and sha256 match for every file.

| File | Bytes | Rows | sha256 |
|---|---:|---:|---|
| `experiment_19_dismantling/results/exp19_stage2_exp19_A0_answer_only/predictions.jsonl` | 987074 | 1296 | `cb986a4a9283e65e2c25fbc994d01778fda5af2f1062771e572264b1b71c7e03` |
| `experiment_19_dismantling/results/exp19_stage2_exp19_A0_answer_only/run_manifest.json` | 1179 | None | `076e358ce735960fadbc61002415df707bf97b9c16552a2dc3cccc120cfa59ba` |
| `experiment_19_dismantling/results/exp19_stage2_exp19_A1_full_scaffold/predictions.jsonl` | 2507997 | 1296 | `c62a3017b084d29e92ca85fffe54f8f805e474b60094e734d94e665ccd20a9fd` |
| `experiment_19_dismantling/results/exp19_stage2_exp19_A1_full_scaffold/run_manifest.json` | 1180 | None | `e1d5f7fec7c5133a454e401fdb3d1f5399875042ed8a1ecd5212435bfb66cde2` |
| `experiment_19_dismantling/results/exp19_stage2_exp19_smoke_A1_full_scaffold/predictions.jsonl` | 209125 | 108 | `70ae2c42c65e4664cdcada66f65cceac49f0dd806c46e73a0fc95770ff502668` |
| `experiment_19_dismantling/results/smoke_gate_stage2.json` | 1220 | None | `364eb6b2fe650bc7aabb8ceb68b59932dc3f916d0ebe9ed8b84649844fb07513` |
| `analysis_stage2.json` | 14548 | None | `fd813c012242c65d94e72cf8d540d6ec6bedd48bbf27d359219d4ede0fcd0031` |

Order of events (UTC, 2026-12-31): provenance commits 13:32:45
(70118e3) and 13:35:14 (d218dba) preceded any Stage 2 output; smoke run
manifest start 13:41:09, A0 start 13:58:23, A1 start 14:32:36
(run-manifest `started_unix`); raw-output hash commit a717490 at 18:47:57.
Deviation, stated in RAW_OUTPUT_HASHES_STAGE2.json itself and repeated here:
**the audit analysis was already computed locally before the output hashes
were committed**; the hash commit records hashes and row counts before the
results were presented as final, but it was not a hash-before-analysis
commit. No locked labels or PII are included in that record or this file.

## Deviations and limitations (complete list for this record)

1. Classification corrected to INCONCLUSIVE-GATE; compound first label
   superseded (above). P1 never measured on Mistral; P3 not met.
2. Analysis computed before output hashes were committed (above).
3. Pin changes to `exp19/runner.py`, `config.json`, `scripts/make_package.py`
   vs the frozen manifest (declared in STAGE2_PIN_ADDENDUM.md); notebook
   difference not declared in that addendum (above).
4. `resolved_revision: null` in all run manifests; resolved evidence is
   `__huggingface_repos__.json` only (above).
5. Stage 2 main-run A1 M1-M5 not available in the saved audit (above).
6. No sham (A2) arm on Mistral, so whole-scaffold descriptive contrasts
   only; no connectivity/format separation on Mistral.
7. No human QA (recorded limitation in config.json, as Exp16/18).
8. Single Stage 2 model family and the same 432 graphs as Stage 1 (paired
   by design, disclosed in the scope note); the graph set is now seen.

## Provenance files re-uploaded unchanged with this record

The five PR #3 files (head a71749029664b6cbe5e6ef5258650b16a168d3fe) are
re-uploaded byte for byte so provenance reaches main together with these
results; PR #3 itself stays open until this branch is merged and reviewed.
Their paths, bytes, sha256 and Git blob IDs are listed in the board report
for this closure item and are verifiable against PR #3.
