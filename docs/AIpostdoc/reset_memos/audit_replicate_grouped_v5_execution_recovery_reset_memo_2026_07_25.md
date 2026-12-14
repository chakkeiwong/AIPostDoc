# Audit-Replicate Grouped V5 Execution Recovery Reset Memo

Date: 2026-07-25
Lane: `audit_replicate_controller` only
Status: `STOPPED_FOR_CLEAN_RESTART_AUDIT`
Commit at stop: `0ac6dc4b718a54aa8c6ba096e02bdbc15d3d006f` on `main`
Working tree: dirty; Audit-Replicate work is uncommitted
Commit/push: not authorized and not performed

## Read This First

The prior execution became unreliable as a supervisory process. It repeatedly
misclassified owned same-lane changes as evidence of an outside writer,
attempted to reconstruct provenance from incomplete session memory, and later
made a family-level v3 comparison that the retained artifacts did not support.
The comparison was corrected before this memo: aggregate v3-to-v5 improvement
is supported, but exact family transitions and absence of family regression are
`not checked` because the retained v3 score rows are no longer present.

Do not continue Phase 10e immediately. First perform the restart audit below.
Do not revert, overwrite, delete, commit, or push anything during that audit.

## Mission

The lane mission remains:

```text
exact replication where evidence and artifacts allow;
otherwise strongest defensible reconstruction plus true-blocker certificate
```

The active product gap remains the generic scientific middle:

```text
raw paper and code corpus
-> paper-neutral scientific relations and evidence obligations
-> specialist review and conflict-preserving adjudication
-> reviewed recipe
-> existing execution, reconstruction, report, and close path
```

Corenflos is an exposed development regression. It is not validation evidence,
a held-out paper, or the product mission. No Corenflos identifier, expected
answer, source path, or reference-family rule may enter production logic.

## Authoritative Control Files

Read in this order:

1. `docs/AIpostdoc/audit_replicate_controller/mission_control.md`
2. `docs/AIpostdoc/audit_replicate_controller/state.json`
3. `docs/AIpostdoc/audit_replicate_controller/milestones.json`
4. this reset memo
5. `docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24_result.md`
6. `docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22_result.md`
7. `docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24.md`

Then run:

```bash
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

The machine-readable active-frontier block near the end of mission control,
not older historical prose, controls the restart action.

## Provenance Rule After Restart

There is one owner of this Audit-Replicate lane. Root-agent edits, managed
reviewer edits, crash recovery, and compacted-session recovery are all owned
same-lane work.

The following are not evidence of another writer:

- `git status` or a dirty path;
- a changed hash or timestamp;
- a file appearing while an owned reviewer runs;
- an edit absent from the new agent's memory or turn-local journal;
- a managed subagent writing its assigned result;
- a patch-context mismatch;
- session compaction, editor crash, or missing conversational history.

Treat every current Audit-Replicate source, test, plan, mission-control, and
`/tmp` artifact as owned resumed work. Stop for interference only with positive
evidence of a separately identified writer or an irreconcilable simultaneous
edit. Do not use ownership detection as a substitute for reading and testing
the current content.

All `docs/AIpostdoc/finalBGS/` and BGS plan artifacts are outside this lane.
Preserve and ignore them. Their presence in `git status` is not an
Audit-Replicate problem.

## Verified Phase 10d Result

Phase 10d grouped the MathDevMCP static nominations and routed them through
the existing generic obligation, packet, specialist-review, adjudication, and
candidate-projection interfaces.

The clean v5 preparation recorded:

```text
obligations:          410
selected:             103
deferred:             307
raw sidecar members:   24
grouped obligations:   13
selected groups:       13
unowned selected:       0
single-owner vetoes:    0
```

All four packet roles validated. Adjudication produced:

```text
candidate_finding_supported:       10
candidate_rejected:                 7
unresolved_evidence_required:      46
unresolved_mixed_evidence:         37
unresolved_specialist_conflict:     3
deferred_unreviewed_not_cleared:  307
```

The repeated v5 frozen-development score was byte-identical:

```text
exact_or_substantively_equivalent:  1 / 17
partial:                             2 / 17
missed:                             14 / 17
critical_not_exact:                  8
mapped_candidates:                   4 / 10
unmatched_candidates:                6 / 10
```

The retained v3 aggregate was `0 exact / 1 partial / 16 missed`, with nine
critical families not exact. This supports an aggregate improvement of one
exact, one partial, two fewer misses, and one fewer critical family not exact.
It does not support a family-by-family transition claim because the immutable
v3 score rows were not retained and the `/tmp` v3 score is absent.

V5 itself scores:

- `R11` custom-gradient clipping: exact;
- `R06` batched termination: partial;
- `R10` additional-state transport: partial;
- all other frozen families: missed.

The unchanged development gate is at least `15/17` exact and every critical
family exact. It failed. Validation and held-out execution remain blocked.

Decision:

```text
valid_improvement_but_development_gate_still_failed_continue_generic_repair
```

This decision permits a later paper-neutral repair plan after restart audit. It
does not authorize immediate v6 execution, validation unblinding, held-out
work, author-code execution, network, install, GPU, publication, commit/push,
or claim/default/product promotion.

## Frozen V5 Artifacts

Do not overwrite or delete these paths during restart audit:

```text
/tmp/corenflos21_fresh_blind_raw_corpus_v5_mathdev_grouped
/tmp/corenflos21_generic_scientific_engine_v5_mathdev_grouped
/tmp/corenflos21_specialist_workers_v5_mathdev_grouped
```

Key hashes:

| Artifact | SHA-256 |
| --- | --- |
| tracked v5 result | `afc0578758357699a52cdb0e064dd4bd27312765c572872743fe8309e732e40d` |
| manifest | `b7a1d68def8a7cccf40c042b96219d80219544d08c1dbc1db7de6561376cd5a9` |
| state | `4ec2c6086c0e3c15239bfba24cfcb4f2f9158b5d51f42efb1bb00e780ecb279b` |
| adjudication | `19e8e5ad5d062061a7a60df90006c82c5129dcc850d79cb622f97d95eeb12aba` |
| candidate | `d0129338f33451a1ec93981f983c95b0ff6029b6d6f6a4d7764b1cf453b35d00` |
| score and repeat | `7e5bb715d3b9b33fb98a14c46436e7e81ce09143b1cbcb9b779fb009ac290c52` |
| mathematics receipt | `e0adb2f6b1fa1e4cbd62dccc89df144909f50617714a1b14d396f9607fd32df7` |
| state/control receipt | `b92ac7c1a4beb1a0c7eb919c354e68e27b55f40ddb3ec6ccd07786f65d091ab8` |
| experiments receipt | `7aa20ac75cfc5dc80bcb819684fcbd43ad9f4a75fa917a2ec0557b8975808eb9` |
| reproducibility receipt | `c701301da331c586056fc80aba12a2f697f3da95da6400436e47090a729902b4` |

The reproducibility reviewer that had completed its analysis was lost at the
editor crash before writing its result and could not be resumed through the
managed-agent interface. Only that missing role was replaced. Its result
covered all 55 obligations and all 16 grouped members. Missing identity fields
were completed from its actual managed session; the adapter reported
`scientific_content_changed: false`.

## Current Working Tree

The Audit-Replicate working tree is intentionally dirty and uncommitted. Do
not infer ownership from this list.

Verified Phase 10c/10d implementation and evidence surfaces include:

```text
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/AIpostdoc/audit_replicate_controller/mission_control.md
docs/AIpostdoc/audit_replicate_controller/state.json
docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md
docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22_result.md
docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24.md
docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24_result.md
docs/plans/audit_replicate_mathdevmcp_sidecar_feasibility_2026_07_24.md
docs/plans/audit_replicate_mathdevmcp_sidecar_feasibility_2026_07_24_result.md
src/dynaremcp/audit/adjudication.py
src/dynaremcp/audit/evidence_obligations.py
src/dynaremcp/audit/mathdev_sidecar.py
src/dynaremcp/audit/scientific_engine.py
src/dynaremcp/audit/specialist_review.py
src/dynaremcp/cli.py
tests/test_audit_adjudication.py
tests/test_audit_evidence_obligations.py
tests/test_audit_mathdev_sidecar.py
tests/test_audit_scientific_engine.py
tests/test_audit_specialist_review.py
```

The following owned resumed changes are logically related to physical source
coordinates but were not identified in the recovered Phase 10d implementation
summary. They must be audited before they are accepted as part of Phase 10d or
used as a Phase 10e baseline:

```text
src/dynaremcp/audit/source_graph.py
src/dynaremcp/audit/scientific_graphs.py
tests/test_audit_scientific_graphs.py
```

They introduce LF-based `physical_source_lines`, prevent form-feed characters
from shifting physical anchors, validate graph spans against file line counts,
and add a form-feed regression test. Do not revert them merely because their
turn-level provenance is incomplete. Read the diff, check their necessity for
the v5 corpus and sidecar, run their focused tests, and either incorporate them
with a recorded justification or repair them visibly.

## Last Passing Checks

Immediately before this reset:

```text
57 focused Audit-Replicate tests passed in 1.99s
src/dynaremcp/audit compileall passed
Audit-Replicate mission-control validator accepted with zero errors
repository mission-control validator accepted with zero errors
JSON parsing passed for state and milestones
git diff --check passed
paper-specific production leakage scan returned zero hits
```

The 57-test command did not explicitly include
`tests/test_audit_scientific_graphs.py`; that omission is one reason the source-
coordinate changes require restart audit rather than automatic acceptance.

## What Went Wrong

The scientific pipeline did not corrupt its artifacts, but supervision quality
degraded in four ways:

1. Ownership detection confused content change with actor identity and raised
   repeated false interference alarms.
2. A managed reviewer could not be resumed through `codex exec resume`; a
   replacement was required for the single missing result.
3. The result initially inferred specific v3 family transitions from aggregate
   counts. That inference was unsupported and was corrected to `not checked`.
4. Additional same-lane source-coordinate edits existed outside the recovered
   implementation summary. They are preserved but require deliberate audit.

The restart should therefore prioritize evidence reconciliation over further
feature work. Do not treat the quantity of generated governance or review
artifacts as progress.

## Exact Restart Audit

Perform only these steps before deciding whether Phase 10e can resume:

1. Read the authoritative files and validate mission control.
2. Capture `git status --porcelain=v1` for bookkeeping, not ownership.
3. Review every Audit-Replicate source/test diff against the Phase 10c/10d
   plans and the v5 result. Preserve unrelated BGS work.
4. Audit `physical_source_lines` and source-span validation in particular:
   verify LF, CRLF, trailing newline, empty file, and form-feed semantics;
   verify paper, code, and sidecar anchors share the same coordinate system.
5. Run the complete focused current surface, including source/graph tests:

```bash
pytest -q \
  tests/test_audit_source_graph.py \
  tests/test_audit_scientific_graphs.py \
  tests/test_audit_mathdev_sidecar.py \
  tests/test_audit_evidence_obligations.py \
  tests/test_audit_specialist_review.py \
  tests/test_audit_adjudication.py \
  tests/test_audit_scientific_engine.py \
  tests/test_audit_scientific_scoring.py \
  tests/test_audit_core_architecture.py
```

If `tests/test_audit_source_graph.py` does not exist, locate the actual source-
graph test file with `rg --files tests | rg 'source_graph|scientific_graph'`
and record the substituted command.

6. Run `python3 -m compileall -q src/dynaremcp/audit`, both mission validators,
   `git diff --check`, and the existing paper-specific production leakage scan.
7. Revalidate, but do not regenerate, the frozen v5 artifacts and hashes above.
8. Write one short restart-audit result stating which current changes are
   accepted, repaired, or still unresolved. Only then decide whether to draft
   or execute a Phase 10e plan.

## Phase 10e Boundary

The proposed Phase 10e direction is paper-neutral target/computed/consequence
relation synthesis plus missing-operation and missing-artifact reasoning. That
direction is not yet a reviewed executable plan. A fresh agent must not begin
implementation merely because mission control names it as the next scientific
frontier.

After the restart audit, a Phase 10e plan must skeptically examine:

- whether the `15/17` development gate is realistic or causing reference
  overfitting;
- whether missing families require generic static relations, specialist
  reasoning, bounded runtime, or evidence absent from the corpus;
- whether scorer aliases are measuring actual findings or wording overlap;
- whether Corenflos has been overused as a development target;
- whether a smaller independent validation design should precede another large
  Corenflos repair loop;
- whether the current generic engine architecture is producing useful audits
  or merely optimizing a frozen answer-key score.

Do not change the frozen reference, aliases, or threshold during the same
development version. If the evaluation design itself is judged unsound, stop
and write a replacement evaluation proposal rather than tuning production code
to the current score.

## Authority And Nonclaims

Standing authority covers read-only inspection, local edits in this lane,
focused tests, and short CPU-only diagnostics. This memo does not authorize:

- commit or push;
- network or install;
- GPU use;
- author-code execution;
- destructive cleanup;
- source-data mutation;
- validation unblinding or held-out execution;
- publication or release;
- scientific, default, product, or readiness promotion.

Do not claim runtime correctness, complete defect recall, arbitrary-paper
readiness, generic validation, held-out generalization, or product readiness.

## Restart Verdict

```text
phase10d_result_preserved
supervisory_execution_requires_restart_audit
phase10e_not_authorized_for_immediate_execution
```

The next agent's first task is evidence reconciliation, not another blind run.
