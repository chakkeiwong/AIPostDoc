# AI Junior PI Builder-Visualization Repair Plan

Date: 2026-06-16

Master frontier:

```text
AI_JUNIOR_PI_BUILDER_VISUALIZATION_REPAIR
```

Antecedent:

```text
0.859BZ. completed AI Junior PI name-to-content build repair
```

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Actual-Reader Failure

The previous repair reduced the number of floating build names, but it still does not meet the
actual proposal standard:

```text
The reviewer can visualize the implementation work and can feel that he even knows how to do it
after reading the proposal.
```

This is stronger than "the proposal names concrete files." A reviewer should be able to see the
implementation path: which function to write first, what it returns, which file changes after each
command, which assertion proves the protected behavior, and where the first month of work is
actually spent.

## Repair Rule

```text
BUILDER_VISUALIZATION_REPAIR
```

The build section must show enough implementation detail that a technically competent reviewer can
imagine assigning PR-01 to a first-year PhD student or junior engineer.

Required content:

- empty-package-to-first-demo sequence;
- the exact first five functions or methods to implement;
- command-by-command file mutations;
- minimal data types or dataclasses in plain Python terms;
- validator logic with return values;
- protected wrapper control flow;
- first pytest file as an executable mental model;
- where stubs are acceptable and where they are not;
- what a first-week, second-week, and first-month builder actually does.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| adding more vocabulary | `MATERIAL FLAW TO AVOID`: repair must use function names, return values, files, and assertions |
| turning proposal into code documentation | `PASS_WITH_LIMIT`: include enough code-path detail for believability, but keep prose human |
| overclaiming implementation | `PASS_WITH_LIMIT`: this remains proposal design, not implemented product |
| hiding hard work | `MATERIAL FLAW TO AVOID`: explicitly name why reliability takes months, not days |
| repeating prior object-card repair | `MATERIAL FLAW TO AVOID`: object cards are not enough; show build sequence and file mutation |

Audit verdict:

```text
PASS_FOR_BUILDER_VISUALIZATION_REPAIR
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal be repaired so a reviewer can visualize the implementation work and feel they know how the first slice would be built? |
| baseline | 62-page proposal after name-to-content repair |
| primary criterion | build section includes empty-package-to-first-demo walkthrough, function boundaries, command/file mutation sequence, dataclass-like records, validator return behavior, protected wrapper flow, and first pytest file |
| veto diagnostics | still reads like component names; still says CLI/gate/workflow without how to build; reviewer cannot imagine the first PR; no command/file mutation table or equivalent prose |
| explanatory diagnostics | rendered text scan for builder walkthrough, function names, file mutation path, pytest assertions, week-one work |
| result artifact | patched TeX/PDF/text, review, close record, master row |

## Planned Patch

Patch the proposal in the existing build layer:

1. Add `A Builder's First Week: From Empty Package To First Blocked File`.
2. Add the first functions and their return contracts:
   - `init_task(...) -> RunDir`
   - `append_evidence(...) -> EvidenceRecord`
   - `classify_action(...) -> ActionProposal`
   - `validate_review_packet(...) -> list[FailedPrecondition]`
   - `prepare_review_packet(...) -> GateVerdict`
3. Add command-by-command file mutation for PR-01.
4. Add a small dataclass-like state model without claiming it is final code.
5. Add protected wrapper pseudocode that explains why `review_packet.md` is not written.
6. Add first-week and first-month implementation story.
7. Retain human-readable prose and avoid a dry API table.

## Non-Claims

This plan authorizes proposal prose/design repair only. It does not implement the product, certify
product capability, certify funding readiness, certify proposal acceptance, authorize runtime or
model-file work, authorize `.mod`/YAML work, or claim unsupervised autonomy.
