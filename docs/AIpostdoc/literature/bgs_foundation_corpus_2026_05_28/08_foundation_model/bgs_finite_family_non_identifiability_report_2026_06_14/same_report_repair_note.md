# Same-Report Repair Note

Date: 2026-06-14

Artifact repaired:

```text
bgs_finite_family_non_identifiability_report.md
```

## Trigger

The first PDF compilation passed the substance check, but PDF-derived text showed the wide tables
were hard to read. Candidate rows, branch evidence, and blocker rows were split into table-column
fragments. That would make the senior-PI reading experience worse even though the scientific
content was present.

## Repair Applied

The report body itself was repaired. The repair replaced:

- the source-lineage table with short labeled paragraphs;
- the eight-candidate table with a grouped candidate list;
- the branch-evidence table with `L64-A`, `L68-A`, and `EQ8-A` subsections;
- the residual-signature table with three compact bullets;
- the non-identifiability blocker table with a compact blocker list.

## Preserved Content

The repair preserved:

- all eight finite candidates;
- planning-leading `cand_l64a_l68a_eq8a`;
- retained L64-B, L68-B, and EQ8-B comparators;
- `L64-C` as a source-boundary item rather than a fake ninth candidate;
- CBL, OBC/ZLB, QE, and YAML guard boundaries;
- optional future `BGS_PLANNING_LEADING_CANDIDATE_DEBUG_CONTRACT`;
- all non-claims.

## Verdict

```text
SAME_REPORT_REPAIR_COMPLETED_FOR_RENDERED_READABILITY
SAME_REPORT_HUMAN_READABLE_REPAIR_COMPLETED_AFTER_ACTUAL_READER_FAILURE
```

The first repair solved table readability but failed human comprehension. The later human-readable
repair rewrote the report around the plain-English bottom line and demoted candidate labels to the
audit appendix. The repair is reader-facing and same-artifact. It is not a new scientific claim,
not a runtime step, and not a model-selection step.
