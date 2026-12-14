# D241 Phase Result: Committee Code Evidence Index

Date: 2026-06-30

## Verdict

```text
D241_COMMITTEE_CODE_EVIDENCE_INDEX_BUILT_BLOCKERS_OPEN
```

## What D241 Did

D241 created a committee-facing code evidence index for the D240 limited-B16
report. The index connects the report's computational claims to exact preserved
files and states the nonclaims attached to each claim class.

Primary artifact:

```text
committee_code_evidence_index_d241.md
```

Machine-checkable support:

```text
code_evidence_manifest_d241.tsv
validate_d241_code_evidence_index.py
d241_validation_result.json
```

## Validation Result

The validator passed:

```text
verdict: PASS
manifest_rows: 15
missing_required_artifacts: []
hash_mismatch_artifacts: []
missing_required_phrases: []
forbidden_phrase_hits: []
```

## What The Index Establishes

- The D240 PDF/source/text artifacts are preserved.
- The limited-B16 pydsge/Dynare bridge artifacts are preserved:
  package-local YAML, data CSV, Dynare `.mod`, mode object, mapping table, and
  objective-accounting table.
- The D140 author-output replay result is preserved.
- The D157 exact-OBC/approximation-boundary result is preserved.
- The D199/D236 fresh-regeneration and effect-size claim-ladder artifacts are
  preserved.
- The D238 synthetic/known-truth boundary and D239 scope certificate are
  preserved.

## Scientific Status

D241 does not close any committee scientific blocker. It improves traceability:
a committee reader can now locate the current code evidence and see which
claim class each artifact supports.

The six committee blockers remain open or limited exactly as stated in D240.

## Next Valid Frontier

The next report-facing step is a reader-polish/references pass on D240. The
next science-facing step is a new active-CBL/full-BGS repair program with a
five-object CBL contract before downstream posterior, OBC/effect-size,
regeneration, and synthetic gates are rerun.

