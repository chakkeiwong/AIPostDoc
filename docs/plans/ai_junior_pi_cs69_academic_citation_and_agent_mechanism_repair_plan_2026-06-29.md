# CS69 Academic Citation And Agent-Mechanism Repair Plan

Date: 2026-06-29

Status: completed with limits after same-artifact repair and bounded Claude read-only review

## Objective

Repair two serious reviewer risks in the canonical AI Junior PI v0 proposal:

1. Replace the newly added CS68 footnote-style citations with a normal academic citation and bibliography
   format.
2. Strengthen the post-case-study argument so it does not sound like: "after many failures, more funding
   will make us succeed next time." The proposal must explain which repeated behaviors are caused by which
   agent mechanisms, why prior attempts failed, what design changes the authority path this time, and how
   each claim would be tested.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the proposal now satisfy a serious former academic reviewer who expects normal citations and a non-handwavy mechanism argument after repeated agent failures? |
| baseline | Current CS68 uses footnote citations and has a good but still somewhat high-level root-cause/intervention discussion. |
| primary criterion | Canonical proposal compiles with `\cite{...}` references and an end bibliography; post-case-study section maps repeated agent behaviors to mechanism, failed prior intervention, new design authority change, and test. |
| veto diagnostics | Footnote citations remain in CS68; bibliography missing; solution still says "controller" generically; new section claims implementation/proof/funding readiness; table becomes unreadable; private artifact IDs replace public explanation. |
| explanatory diagnostics | LaTeX build, text extraction, log scan, anchor check, local skeptical read. |
| not concluded | final proposal readiness, funding readiness, product capability, benchmark win, implementation readiness, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, unsupervised autonomy. |
| preserving artifacts | plan, master-plan row, same-proposal TeX patch, rendered PDF/text, close record. |

## Skeptical Audit

Risk: Bibliography conversion could become formatting-only.

Response: Pair citation repair with a substantive post-case-study mechanism section.

Risk: The mechanism section could repeat CS68 in new words.

Response: Use a stricter pattern: behavior, agent mechanism, why prior attempts failed, design change,
test. Each row/paragraph must name a concrete action or gate.

Risk: A long table could hurt readability.

Response: Prefer prose list or compact paragraphs. If a table causes overfull boxes or looks like a
ledger, convert it to reader-facing prose.

Risk: The section could overclaim that AI Junior PI will overcome all agent behavior.

Response: State that the design changes the authority path and creates testable refusal/continuation
conditions; success remains a prototype/benchmark hypothesis.

Audit verdict:

```text
PASS_TO_EXECUTE_CS69_ACADEMIC_CITATION_AND_AGENT_MECHANISM_REPAIR
```

## Stop Conditions

Valid stops:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
external_disclosure_boundary
human_product_direction
runtime_or_model_file_authorization
unrepaired_controller_blocker
```

Invalid stops:

```text
plan_written_only
citations_changed_but_not_compiled
mechanism_section_written_but_not_rendered
PDF_compiled_but_text_not_checked
```

## Close Record

Closed: 2026-06-29

Close artifact:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs69_academic_citation_agent_mechanism_repair_close_record_2026_06_29.md`

Claude review artifact:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs69_academic_citation_agent_mechanism_claude_review_result_2026_06_29.md`

Final verification:

- `latexmk` compiled the canonical proposal PDF.
- `pdftotext` refreshed the extracted text.
- `pdfinfo` reports 159 pages.
- Final log scan found only underfull bibliography URL lines.
- No undefined citations, fatal errors, overfull boxes, missing references, or remaining `\footnote{...}` commands were found in the canonical proposal and repaired includes.

Close verdict:

```text
COMPLETED_WITH_LIMITS
```

Limits remain:

- no final proposal readiness;
- no funding readiness;
- no product capability or benchmark win;
- no implementation readiness;
- no BGS correctness claim;
- no runtime/model-file authorization;
- no `.mod`/YAML authorization;
- no unsupervised-autonomy claim.
