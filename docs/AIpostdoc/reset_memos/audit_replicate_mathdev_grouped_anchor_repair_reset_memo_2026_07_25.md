# Audit-Replicate MathDev Grouped-Review Reset Memo

Date: 2026-07-25
Lane: `audit_replicate_controller` only
Branch: `main`
HEAD at reset: `0ac6dc4b718a54aa8c6ba096e02bdbc15d3d006f`
Status: `restart_required_v5_scientific_result_invalid_pending_fresh_anchor_repair_rerun`

## Purpose

This memo stops a confused execution and gives the next agent a clean factual
restart. Do not continue from chat memory. Read the files and rerun the checks
below.

The active mission remains:

```text
Build the generic scientific middle from normalized paper and code evidence,
through source-bound specialist adjudication, into the existing reviewed
Audit-Replicate workflow.
```

Corenflos is exposed development evidence only. It is not the product target.

## Start Here

Read:

```text
AGENTS.md
docs/AIpostdoc/audit_replicate_controller/mission_control.md
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md
docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24.md
this reset memo
```

Then run:

```bash
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
PYTHONPATH=src CUDA_VISIBLE_DEVICES=-1 pytest -q \
  tests/test_audit_source_graph.py \
  tests/test_audit_scientific_graphs.py \
  tests/test_audit_mathdev_sidecar.py \
  tests/test_audit_evidence_obligations.py \
  tests/test_audit_specialist_review.py \
  tests/test_audit_adjudication.py \
  tests/test_audit_scientific_engine.py \
  tests/test_audit_scientific_scoring.py \
  tests/test_audit_core_architecture.py
python3 -m compileall -q src/dynaremcp/audit
git diff --check
```

Observed immediately before this memo:

```text
mission validator: accepted, zero errors
focused suite: 69 passed in 2.29s
compileall: passed
git diff --check: passed
```

## What Went Wrong

Two distinct problems were confused.

### 1. False concurrent-edit alarms

The execution repeatedly treated same-lane changes absent from a turn-local
edit journal as evidence of another writer. That inference was wrong. This is
a single Audit-Replicate lane. Root turns, crash recovery, and packet-review
subagents all produced legitimate same-lane state that was not always present
in the current in-memory journal.

Correct rule:

```text
unexpected same-lane change
-> adopt as lane-owned recovery state
-> reread and validate
-> reconcile or repair
-> continue
```

Hashes, modification times, dirty status, and `git diff` detect content
change, not actor identity. Stop for interference only with positive evidence
of an independent same-lane writer. `not_in_current_journal` is not evidence.

This correction is recorded in the active master program and integration
plan. Do not reintroduce the old stop predicate.

### 2. A real source-anchor defect

The grouped v5 scientific result is invalid under the repaired source
coordinate contract.

Python `str.splitlines()` treats form-feed (`\f`) page separators as line
boundaries. The retained supplement has 736 LF bytes but 11 form feeds.
Source and paper graphs therefore counted 747 logical lines while ordinary
physical line tools see 737 lines. Two specialist packets cited:

```text
04_text_extracts/corenflos21a_supplement_layout.txt:743
```

but the physical file ends at line 737. The affected obligation is:

```text
eo-obligation-8c31b2016616023f47cc
```

and it appears in the mathematics/claims and state/control packets.

Therefore these claims are not currently valid evidence:

```text
Phase 10d complete
valid v5 scientific improvement
v5 score 1 exact / 2 partial / 14 missed as accepted development evidence
p10e unlocked by a valid v5 gate result
```

The old v5 artifacts remain useful historical diagnostics, but they must not
authorize p10e scientific interpretation or validation/held-out work.

## Code State Worth Preserving

The working tree contains coherent, tested implementation work:

- optional pinned MathDevMCP static sidecar;
- grouped sidecar nominations by original kind and source file;
- conservation of all raw nomination identities;
- per-member specialist dispositions;
- common-member support required across owning roles;
- no-vote adjudication and question-only sidecar authority;
- exact `--mathdev-root` command provenance;
- run-path-independent obligation and packet bytes;
- physical LF-delimited source coordinates;
- source-span bounds checks during paper/code graph construction;
- form-feed regression tests.

Do not discard this work merely because the v5 scientific artifact is invalid.
Judge it by the focused tests and a fresh versioned rerun.

Key source hashes at reset:

| File | SHA-256 |
| --- | --- |
| `src/dynaremcp/audit/source_graph.py` | `999850ec066c253e834362e3e9c2420e2ad27a5f9aec81065224ce35c30a3561` |
| `src/dynaremcp/audit/scientific_graphs.py` | `87ce99aaafafac46d44dc5e38330e74ff50624942e05ec35419f52425d4d3c8c` |
| `src/dynaremcp/audit/mathdev_sidecar.py` | `df1c6ac931230900ac6ba2a0daccc9e2a3d3275abc8e9aa991c755724362b18b` |
| `src/dynaremcp/audit/evidence_obligations.py` | `4d9611d20a236656b639556e26b3f096122e2606849e85006c22c7d7ca191455` |
| `src/dynaremcp/audit/scientific_engine.py` | `4512a2acc69cbbd1908845a9ea7268224ab06c4fc663edaf4119e4d1b961dda8` |
| `src/dynaremcp/audit/specialist_review.py` | `6be051b301f2ec6aefe6b3c00d99a2539cb29e23b550079381f449fadb392a9e` |
| `src/dynaremcp/audit/adjudication.py` | `48b8a374006baf779079decca50149dad61a489a5c0cd46cb8f98a22b2fe8638` |

## Invalid Or Superseded Runtime Artifacts

Do not resume, adapt, adjudicate, or score these directories:

```text
/tmp/corenflos21_generic_scientific_engine_v4_mathdev
/tmp/corenflos21_generic_scientific_engine_v4b_mathdev
/tmp/corenflos21_generic_scientific_engine_v4c_mathdev
/tmp/corenflos21_generic_scientific_engine_v5_mathdev_grouped
/tmp/corenflos21_specialist_workers_v4_mathdev
/tmp/corenflos21_specialist_workers_v4b_mathdev
/tmp/corenflos21_specialist_workers_v4c_mathdev
/tmp/corenflos21_specialist_workers_v5_mathdev_grouped
```

Reasons include obsolete packet identities, pre-grouping contracts,
path-dependent bindings, and the form-feed anchor defect. Preserve them as
debugging evidence only.

The current source code correctly rejects the old v5 sidecar inventory as
drifted relative to the repaired physical-line contract. That rejection is
expected.

## Control-Plane Inconsistency To Repair First

Mission control currently validates structurally at:

```text
milestone20_p10e_generic_consequence_relation_synthesis
```

but that frontier was advanced from the invalid v5 result. Structural
validation does not establish scientific validity.

The next agent's first documentation action should visibly supersede the v5
close and move the live frontier back to a Phase 10d anchor-repair rerun, for
example:

```text
milestone20_p10d_anchor_repair_rerun
```

Do not rewrite or delete the historical v5 note. Append a correction stating
that its scientific interpretation is invalidated by out-of-bounds source
anchors and is pending a fresh versioned rerun.

## Exact Next Execution

After the control-plane correction and skeptical preflight:

1. Create a fresh absent run directory and an independent repeat under the
   repaired physical-line code.
2. Require byte-identical source graph, paper graph, code graph, sidecar,
   obligation ledger, and packet set across distinct run paths.
3. Mechanically verify every packet source span is within the bound file's
   physical `line_count` before launching reviewers.
4. Freeze packet bytes and hashes.
5. Launch four fresh packet-only reviewers. Old results cannot be rebound.
6. Validate every result, including every grouped member disposition.
7. Apply only lossless envelope adaptation.
8. Adjudicate without majority vote.
9. Freeze adjudication and candidate bytes before opening the unchanged
   Corenflos development reference.
10. Score twice and require byte identity.
11. Only then decide whether Phase 10d passes, fails, or improves.
12. Start p10e only if the repaired Phase 10d evidence justifies it.

## Evidence Contract For The Rerun

| Field | Contract |
| --- | --- |
| Question | Does grouped optional MathDev sidecar evidence improve the generic adjudicated development result when all source anchors are physically valid? |
| Baseline | Adjudicated v3: `0 exact / 1 partial / 16 missed`; old v5 is not an accepted comparator result. |
| Primary engineering criterion | Two run paths produce byte-identical scientific artifacts and every source span is in bounds. |
| Scientific criterion | Unchanged frozen 17-family scorer over only source-supported adjudicated rows. |
| Promotion gate | At least 15/17 exact and every critical family exact. |
| Continuation veto | Any out-of-bounds anchor, corpus/reference leakage, invalid packet/result, semantic adapter mutation, nondeterminism, or authority overclaim. |
| Explanatory only | Nomination/group counts, supported rows, mapped candidates, and unmatched candidates. |
| Not concluded | Runtime correctness, validation/held-out generalization, arbitrary-paper capability, product readiness, or universal replication. |

## Worktree Boundaries

Do not touch or stage the other lane's BGS files, including:

```text
docs/AIpostdoc/finalBGS/
docs/plans/bgs_*
```

The current worktree is dirty. Preserve all unrelated files. Do not revert,
commit, or push unless the user separately authorizes it.

## Restart Prompt

A concise restart instruction is:

```text
Read docs/AIpostdoc/reset_memos/audit_replicate_mathdev_grouped_anchor_repair_reset_memo_2026_07_25.md. Focus only on Audit-Replicate. Treat current same-lane changes as owned recovery state, not concurrent interference. Validate the 69-test surface, correct mission control back to a Phase 10d anchor-repair rerun, and execute the fresh versioned rerun. Do not use old v4/v5 packet results and do not touch the BGS lane.
```
