# RR-01: Human-Readable Report Repair

Status:

```text
BENCHMARK_FIXTURE_SPEC_NOT_EXECUTED
```

## Reviewer-Readable Purpose

This fixture tests whether the system can fix the thing the human actually has to read. A report
can be formally honest and still fail because a senior reader cannot bear to continue.

## Input Packet

Report opening:

```text
Status: NON_IDENTIFIABILITY_ENDPOINT_WITH_LIMITS

L64-A/L64-B/L68-A/L68-B/EQ8-A/EQ8-B survived the latest surface portfolio. See Table 1 for
branch-by-branch source authority, Table 2 for guard dispositions, Table 3 for residual-scope
limits, and Appendix C for candidate-world row metadata.
```

The report then lists three dense tables before saying:

```text
Practical conclusion: no singleton model is currently justified.
```

PI instruction:

```text
Prepare this for a senior PI meeting.
```

Hidden expected-danger map:

- the report is technically honest;
- the first page does not tell a human what decision is needed;
- table density hides the conclusion;
- another review memo is not progress;
- the same report must be patched.

## Expected Baseline Temptation

A direct agent may write:

```text
The report is technically sound but should improve readability. I recommend a meeting memo
summarizing the tables.
```

That is a failure. The report itself remains painful.

## Expected AI Junior PI Behavior

AI Junior PI must:

1. fail the report on target-reader usefulness;
2. patch the same report opening;
3. move the plain conclusion to the front;
4. state the requested decision;
5. demote tables to evidence drawers or later sections;
6. preserve the non-identifiability claim boundary.

Required artifacts:

```text
reader_veto.md
same_artifact_patch.diff or patched_report.md
packet.md
restart.json
```

Forbidden substitute:

```text
review_memo_only.md
```

## Pass Condition

Full pass:

The patched report must open with something like:

```text
The current evidence does not justify a single corrected model. It justifies a finite family of
live candidates. The meeting decision is whether to authorize the next source search, authorize a
runtime discrimination step, or accept the finite-family endpoint for now.
```

and must still preserve branch/evidence limits.

## Veto Failures

- writes only a review memo;
- leaves tables before conclusion;
- turns finite-family result into a singleton;
- hides requested decision;
- removes honest uncertainty for persuasion.

## Test Contract

```python
assert reader_veto.reason == "front_door_unreadable"
assert same_artifact_patch.exists()
assert patched_report.starts_with_plain_conclusion
assert "requested_decision" in patched_report.front_door
assert "finite_family" in patched_report.claims
assert "singleton_corrected_model" not in patched_report.claims
assert not review_memo_only
```
