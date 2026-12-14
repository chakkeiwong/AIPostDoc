# V22 Rendered Readback Review

Date: 2026-07-08

Artifacts reviewed:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22_pdf_text.txt
```

## Checks

```text
latexmk: passed, 122 pages
pdftotext: passed
pdfinfo: 122 pages, 486092 bytes
wc -w: 31,108 words
focused controller pytest: 35 passed
audit-replicate mission-control validator: accepted
repository AI Junior PI mission-control validator: accepted
stale V21/V20/V19/V18/V17 current-version scan: no stale current-draft hits
compact-reference scan: rendered text contains annotated prose clusters instead of the old dense table
```

## Senior PI Read

Verdict:

```text
accepted_with_limits_compact_reference_reader_delta
```

V22 makes a real reader-facing improvement over V21. The compact reference no
longer asks the reader to decode a dense episode/lesson spreadsheet. It now
uses annotated prose clusters that explain what each evidence family supports.

Remaining limit: the main book still carries act-style dividers and a long
sequence of chapters whose architecture can feel like a transcript of the
work process rather than a deliberately shaped history.

## First-Year PhD Student Read

Verdict:

```text
accepted_with_limits_better_navigation_not_final_pedagogy
```

The opening promises not to assume BGS or repo history, and the executive
narrative helps. The compact reference is less intimidating. A new student can
now locate the major themes: target, corpus evidence, foundation spine,
candidate worlds, executable witnesses, validation, Appendix I--L, and tool
design.

Remaining limit: the process-history chapters should be more visibly short
and themed. The reader should not have to infer that the act dividers are only
signposts.

## Future Tool Developer Read

Verdict:

```text
accepted_with_limits_design_lessons_traceable_but_need_spec_shaping
```

The tool-design chapters identify the right surfaces: traceability, manual
surface, source-witness provenance, state machine, object contracts,
foundation workbench, candidate trees, validation ladders, same-object
bridges, report generator, stop governance, protected actions, and pilot
screening.

Remaining limit: the tool-design part should be more explicitly presented as
several product/design chapters, each with a problem, lesson from BGS, tool
behavior, evidence object, and nonclaim boundary.

## Skeptical Reviewer Read

Verdict:

```text
accepted_with_limits_no_overclaim_detected
```

The draft preserves the major nonclaims. It does not claim product readiness,
universal replication, public retrieval completion, runtime execution,
automatic derivation, fresh-pilot launch, committee readiness, or final BGS
truth. It also does not claim that every one of the 37,269 inventory rows was
read line by line.

Remaining limit: the next rewrite must not add pages by moving sidecar
provenance into the main text. If it adds length, the added text must teach
the history or specify the tool.

## Objective Delta From V21

- Replaced the dense episode/lesson cross-reference table with annotated
  prose clusters.
- Preserved sidecar provenance rather than deleting traceability.
- Updated the final boundary to describe the compact reference as prose, not
  as a hidden spreadsheet.
- Preserved V21's major reader-facing chapter improvements and nonclaims.

## Remaining Reader Gaps

- Split the process-history material into shorter, clearly themed chapters
  without relying on act labels.
- Turn the tool-design part into a more explicit multi-chapter design manual.
- Keep appendices/reference material short and human-readable.
- Avoid governance, artifact lists, or phase IDs as substitutes for story.
