# BGS Domain-Reader Preflight R3: Claude Read-Only Packet

Status: `READY_FOR_REVIEW`

## Role

Act only as an independent read-only reader. Do not edit files, run commands,
launch agents, or inspect review history. Evaluate the supplied prose as a
chemist or physicist who knows calculus and elementary probability but does
not already know DSGE, Calvo pricing, state-space estimation, GK, or BGS.

## Artifact

- Rendered PDF: `/tmp/bgs_model_preflight_r3/bgs_domain_reader_rewrite.pdf`
- Cost-to-inflation and statistics source:
  `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/concept_first_frontmatter.tex`
- GK opening source:
  `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex`

Read only these bounded units in the PDF/source:

1. `From productive services to the cost of one more unit` through the opening
   of `A bank whose own funds are scarce`.
2. `How equations become evidence about data` through its transition to the
   detailed report.
3. Chapter 5 from `The source path through the chapter` through `A First-Year
   Reader Map Before The Equations`.

Do not use another review or repair log to infer the intended answer.

## Reader Questions

For each unit answer:

1. Why does this unit appear now?
2. What concrete problem requires its new object?
3. Why is the preceding object insufficient?
4. What do the new symbols mean physically?
5. Why is each important equation needed?
6. Can the derivation be followed without reading later material?
7. Which assumption drives the result?
8. What does the result establish and not establish?
9. Why does the next unit follow?

List only material interruptions with exact source or PDF anchors. Distinguish
a missing derivation from a stylistic preference. Do not demand DSGE prior
knowledge from the target reader.

## Verdict

Return `VERDICT: AGREE` only if all three units can be reconstructed locally by
the target reader. Otherwise return `VERDICT: REVISE` and list the blocking
interruptions first.

Even an `AGREE` verdict establishes only a bounded model preflight. It does not
establish whole-document readability, mathematical truth, source truth, human
panel acceptance, or publication readiness.

