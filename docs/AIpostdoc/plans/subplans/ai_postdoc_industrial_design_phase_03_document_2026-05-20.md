# Phase 3 Subplan: Implementation-Level Industrial Design Document Synthesis

Program: `ai_postdoc_industrial_design_2026_05_20`
Target class: `phase_execution_review_design_document`

## Phase Question

Can the requirements and architecture be synthesized into an industrial-grade
LaTeX design proposal with a clear reader contract, buildable architecture, and
evaluation logic?

## Inputs

- Phase 1 requirements matrix.
- Phase 2 component/API and artifact governance matrices.
- Existing first-cut design document and bibliography.
- Literature evidence notes.

## Exact Outputs

- `ai_postdoc_industrial_design_2026_05_20.tex`
- `ai_postdoc_industrial_design_2026_05_20.bib`
- `ai_postdoc_industrial_design_2026_05_20.pdf`
- build log or execution log recording the build command and result.

## Allowed Actions

- Write LaTeX and bibliography files.
- Compile the document with local LaTeX tooling if available.
- Use existing literature citations already present in the repo.

## Forbidden Actions

- Do not browse or expand literature unless explicitly needed.
- Do not introduce unsupported BGS claims.
- Do not make the document a log bundle.

## Baseline/Comparator

Baseline: the existing first-cut design document.

Comparator: a design proposal whose main chapters are product problem,
requirements, architecture, APIs, governance, evaluation, rollout, and risks.

## Evidence Contract

Question: can the requirements and architecture be synthesized into a buildable
industrial design document?

Primary criterion: the document explains problem, users, non-goals,
requirements, architecture, APIs, artifact states, governance, evaluation,
rollout, failure modes, and implementation path in a way a research-engineering
team can act on.

Vetoes: failed compile, missing reader contract, missing component/API section,
missing evaluation/rollout section, unsupported BGS claims, or log-bundle
structure.

Explanatory diagnostics: PDF build status, section coverage, matrix coverage,
and unresolved warnings that affect readability.

What will not be concluded: that the AI-PostDoc application is implemented, that
future MCP services exist, or that BGS claims are resolved.

Preserved artifact: `.tex`, `.bib`, `.pdf`, build log, `phase_03_execution_log.md`,
and `phase_03_claude_review_round_01.md`.

## Pass/Fail Criterion

Pass if the PDF compiles and the document reads as a buildable design proposal
with traceable requirements, architecture, APIs, governance, evaluation, rollout,
and non-claims. Compilation is necessary but not sufficient. Fail if it is
primarily a narrative of prior work, a log bundle, or a collection of matrices.

## Diagnostics That Can Veto

- LaTeX does not compile.
- Missing reader contract or non-goals.
- Missing architecture and API sections.
- Missing evaluation and rollout section.
- Unsupported claims about BGS correctness or tool implementation.

## Explanatory Diagnostics

- PDF build status.
- Number of sections with direct matrix support.
- Warnings from LaTeX that affect readability.

## Artifact Locations

`docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/`

## Claude Review Prompt

Review target class: `phase_execution_review_design_document`.
Review the TeX, PDF, bibliography, and supporting matrices. Reject if the
document is not industrial-grade, lacks implementation detail, or promotes
design evidence beyond its support.

## Stop/Continue Rule

Continue to Phase 4 only after the design document compiles and review is
accepted or validly blocked. A review attempt must be recorded as
`phase_03_claude_review_round_01.md` or a later numbered round before stopping.
