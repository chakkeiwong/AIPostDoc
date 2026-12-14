# BGS forensic opening repair

Date: 2026-08-02

## Purpose

Create an isolated successor to the 511-page mathematical and notation repair.
Replace only the title and front introduction so that an educated reader knows,
before the technical teaching begins, that this book investigates the BGS paper
and its `pydsge` implementation.  The opening should be interesting,
persuasive, visually memorable, and understandable without prior DSGE
knowledge.  It may use roughly 3--20 rendered pages; explanatory need, not a
page target, controls the length.

## Protected comparator

- PDF:
  `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_2026_08_01.pdf`
- SHA-256:
  `ff6099b2a56526c4b22b58bf1acf287bdec08279673a94583bdff6835277035e`
- 511 pages and 209,921 extracted words
- source root:
  `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_2026_08_01.tex`

The comparator is read-only.  The new candidate uses the
`bgs_forensic_opening_repaired_2026_08_02` namespace and continues to include
the protected candidate's later chapters without editing them.

## Reader contract

By the end of the opening, a technically trained chemist, physicist, or other
non-macroeconomist should be able to explain:

1. why the BGS question about QE is scientifically and economically important;
2. what is surprising about the released investment, inflation, and
   consumption result;
3. why reproducing an author output is different from validating its structural
   interpretation;
4. the main mathematical, model-definition, code, posterior, and lower-bound
   problems found by this investigation;
5. the positive results that survive those problems;
6. why the book teaches the economic foundations before diagnosing BGS; and
7. where the reader can find the paper-level issues, `pydsge` issues, derivations,
   numerical evidence, and final verdict.

## Narrative spine

```text
important QE question
-> striking BGS result
-> public output genuinely reproduces it
-> reproduction does not settle what model or path produced it
-> paper, appendix, and code leave consequential breaks
-> source-led derivation and cross-software reconstruction separate the cases
-> restricted positive result plus exact unresolved claims
-> reading map into the report
```

## Reader-facing design

- Lead with the book's verdict, not a generic recession or a DSGE definition.
- Introduce BGS and `pydsge` by name on the first page after the title.
- Use compact native-TikZ visuals for:
  - the three headline movements;
  - the distinction between output reproduction and structural validation;
  - the paper-to-code translation chain and its breakpoints;
  - the main families of mathematical problems;
  - the investigation's two positive and negative evidence paths; and
  - the reading route through the book.
- Use no long derivation.  Equations belong later; the opening may use numbers,
  signs, and short symbolic labels only when they clarify a visual.
- Use continuous economics prose with restrained humor.  Do not expose
  authoring templates, review states, gates, ledgers, or repository workflow.
- Explain limitations only where they prevent a plausible mistaken inference.

## Source boundaries

The opening may state only findings already established in the report:

- the public author-output path returns approximately `+7.9447%` investment,
  `-0.8965` percentage point annual inflation, and `-1.1552%` consumption;
- the economic mechanism is coherent under its stated assumptions;
- a restricted source-led candidate has bounded multipoint `pydsge`--Dynare
  likelihood support;
- captured public output reproduces central tables and headline paths;
- the public mathematical object contains consequential timing, sign, unit,
  normalization, model-closure, and notation problems;
- the posterior contains a material mechanism-versus-shock ridge;
- the official counterfactual masks have not passed the available exact
  lower-bound path test; and
- the evidence does not establish a unique final full-BGS implementation,
  publication-grade posterior, exact structural headline effect sizes, or exact
  same-object Appendix I--L replication.

## Execution

1. Preserve the comparator hash and create the isolated entry source.
2. Write the new introduction around the narrative spine above.
3. Change the title so the cover identifies a forensic BGS paper-and-code
   reconstruction rather than a general QE textbook.
4. Compile until references and contents settle.
5. Inspect every rendered introduction page plus the first Part and Chapter 1
   openings at readable resolution.
6. Run a local interruption test on the first two introduction pages and a
   cold-reader reconstruction test on the complete opening.
7. Compare the final candidate with the comparator.  Later chapter sources,
   figures, and equations must remain the same route; any loss is a veto.
8. Record the exact PDF hash, page/word delta, rendered findings, and remaining
   human-reader boundary.

## Skeptical plan audit

- **Wrong baseline:** prevented by the protected PDF path and SHA-256 above.
- **Proxy success:** page count, word count, visual count, and compilation are
  regression diagnostics only.  Success is whether the rendered opening
  answers the seven reader questions accurately and engagingly.
- **Local optimization:** the title, verdict, evidence summary, and reading map
  are repaired together; adding one paragraph ahead of the old introduction is
  not sufficient.
- **Textbook regression:** the opening cannot spend its center defining QE or
  DSGE.  Those foundations are introduced only to explain why later chapters
  are necessary for judging BGS.
- **Overclaim risk:** every verdict is copied from or narrowed relative to the
  established report conclusion.  Ambiguity, demonstrated error, reproduction,
  and structural validation remain distinct.
- **Content-collapse risk:** the later 511-page source route is included rather
  than summarized or deleted.  Only the old front introduction and title are
  replaced in the isolated successor.
- **Visual-decoration risk:** every diagram must answer a specific reader
  question and receive interpretation in prose.
- **Stop conditions:** stop and repair if the build fails, the protected hash
  changes, a later chapter is omitted, a visual is clipped or too dense, the
  opening resembles a generic macro textbook, or the conclusion outruns the
  report's evidence.

Audit verdict: the plan directly repairs the reported opening failure while
protecting the complete technical body and the restricted scientific verdict.
Execution may proceed.

## Execution result

Status: `candidate_complete_pi_reader_verdict_pending`

The isolated successor compiled to 515 pages.  Its seven-page introduction
names BGS and `pydsge` immediately, leads with the reproduced headline result
and the restricted scientific verdict, includes regenerated author-output
graphs, separates output replay from structural validation, summarizes the
paper and code findings, and explains why the foundation chapters are needed.
The only change to the protected main source is the title and the introduction
input; every later Part continues through the August 1 protected source route.

The recovered session's final local repair increased the upper trim of the
consumption and inflation graph crops by 5 bp.  This removed residual pixels
from neighboring source-panel titles without altering any plotted series.

The exact result record is:

`docs/AIpostdoc/results/bgs_forensic_opening_repair_result_2026_08_02.md`

No independent or human reader verdict has yet been supplied.  Compilation,
author self-review, and the checks above do not close that boundary.
