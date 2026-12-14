# Table Readability Recalibration Repair Plan

Date: 2026-06-11

Status:

```text
execution_plan_after_target_reader_recalibration
```

## Trigger

The target reader gave direct feedback:

```text
I am a professor for 30 years and a senior industrial practitioner.
I find the table very hard to understand, and do not understand the purpose.
```

This invalidates the prior local/Claude common-sense pass on table readability. A motivated reader
being able to decode a table is not enough. The proposal must make the purpose of each element
obvious to a senior reader without repo training.

## Objective

Repair the same rendered proposal so dense tables no longer carry the main explanation. The body
should state:

- why each section is present;
- what the reader should learn;
- what decision the section supports;
- what the section does not prove.

Tables may remain only when they make the reader's job easier than prose.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal be repaired so a senior professor/industrial reader can understand the purpose of the table-like material without special repo context? |
| baseline | 14-page Russian-doll proposal passed local/Claude persona review but failed direct target-reader table comprehension. |
| primary criterion | Dense core tables are replaced or reframed as human-purpose prose, short lists, and explicit "why this is here / what to learn / decision" cues. |
| veto diagnostics | The proposal still relies on multi-column tables for the main argument; reader must infer the purpose; evidence remains audit-readable but not meeting-readable; non-claims are lost during simplification. |
| explanatory diagnostics | PDF rebuild, text extraction, reduced table count, rendered-text checks for purpose cues, external persona reread focused on table/readability repair. |
| not concluded | No funding readiness, panel readiness, product capability, implementation readiness, thesis progress, BGS correctness, or runtime/model-file authorization. |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: direct target-reader feedback supersedes prior table pass. |
| proxy metric | PASS: table count and page count are diagnostics only; the criterion is reader purpose clarity. |
| missing stop condition | PASS: one same-artifact repair, rebuild/text extraction, focused checks, one external readability review, close addendum. |
| hidden assumption | PASS: do not assume technical seniority implies tolerance for audit tables. |
| artifact mismatch | PASS: repair the proposal PDF itself, not only a side memo. |
| overclaim drift | PASS: simplification must preserve non-claims and product/BGS boundaries. |

Pre-run verdict:

```text
PASS_TO_REPAIR_TABLE_READABILITY_IN_SAME_PROPOSAL_ARTIFACT
```

## Repair Plan

1. Replace the Layer Map table with a reader-question guide.
2. Replace use-case, alternatives, before/after, control-loop, component, state, evaluation, MVP,
   evidence, claim, appendix, risk, milestone, and source-anchor tables with prose or short lists
   where the table is doing compression rather than clarification.
3. Add explicit purpose cues before evidence and appendix sections.
4. Rebuild the PDF and extract text.
5. Check that non-claims and BGS/product boundaries remain.
6. Run a focused external-agent review using senior-reader personas.
7. If the reviewer blocks on a fixable table/readability issue, patch once more.
8. Write a close addendum and patch the master plan.

## Non-Claims

This repair does not certify proposal acceptance, funding readiness, panel readiness, product
capability, implementation readiness, production readiness, thesis progress, BGS correctness,
`.mod`/YAML authorization, pydsge/Dynare runtime readiness, or unsupervised AI-PostDoc autonomy.
