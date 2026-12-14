# BGS Chapter-Body Structural Repair

Date: 2026-08-01

Status: `executed_candidate_built_human_reader_pending`

## Reader-Facing Defect

The 515-page continuous candidate is not structurally acceptable. Chapter 22
contains only an introduction and is immediately displaced by Chapter 23 from
an included file. Chapters 23--26 contain substantial prose and evidence, but
the included file suppresses their section entries from the table of contents.
The result looks like a sequence of chapter shells rather than navigable
chapters with bodies.

## Evidence Contract

The baseline is
`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_2026_07_31.pdf`.
It remains untouched. The repair must answer one question: can the complete
evidence block be rendered as ordinary chapters whose bodies and internal
scientific questions are visible to a reader?

The repair passes only if:

- there is no numbered chapter that ends before substantive body text begins;
- the former Chapter 22 introduction belongs to the chapter whose evidence it
  introduces;
- the evidence chapters expose their section hierarchy in the contents;
- all baseline equation starts, unique labels, figures, and substantive text
  remain present;
- the new PDF has no fatal error, undefined reference, multiply defined label,
  or overfull box; and
- rendered inspection confirms the repaired evidence boundaries.

Compilation, source word count, and chapter-command count are diagnostics, not
proof of a readable chapter.

## Skeptical Preflight

The earlier comparison used the wrong preservation test: it counted equations,
labels, and words in source files, so a heading-only chapter could pass while
its apparent body was emitted under the next chapter. The current test binds
chapter headings to rendered body spans and checks the table of contents.

The repair does not delete the technical record, collapse it into a summary,
or demote the paper and pydsge issues. It changes only chapter ownership and
navigation. The current PDF is the immutable comparator, and the repaired PDF
uses a new filename. This preflight passes.

## Repair

1. Keep the existing source behavior as the default for the protected build.
2. Add a repair flag used only by a new root document.
3. Under that flag, remove the orphan chapter wrapper and carry its introduction
   into the first substantive evidence chapter.
4. Give that chapter a title that describes its actual body.
5. Make its opening guide and four principal scientific questions ordinary
   numbered sections.
6. Do not suppress section entries for the remainder of the evidence block.
7. Build the new root and compare rendered chapters, contents, equations,
   labels, words, figures, references, and representative pages.

## Claim Boundary

This repair can establish that the chapters have bodies and navigable internal
structure. It does not establish that every page is pleasurable to read, that
every derivation is complete, or that a human panel accepts the report.

## Execution Record

The repaired candidate is
`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_repaired_2026_08_01.pdf`.
It was built from the isolated source namespace
`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_repaired_2026_08_01/`.
The protected July 31 candidate remains unchanged.

Final checks passed:

- 512 PDF pages;
- 205,957 extracted words;
- 1,231 labels;
- 475 equation environments;
- 247 visual render markers;
- 272 whole-document units;
- no fatal, undefined-reference, multiply-defined-label, or overfull-box
  findings; and
- rendered inspection of the repaired Chapter 22 and Chapter 23 boundaries.

The content-preservation and rendered findings are recorded in
`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_repaired_2026_08_01/final_comparison_and_audit_2026_08_01.md`.
