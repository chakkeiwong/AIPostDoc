# AI Junior PI CS69 Handoff Reset Memo

Date: 2026-06-29

## Current State

The AI Junior PI full proposal v0 has been repaired after the PI objected that serious former academics
would distrust footnote-style scholarly references and would not believe that attempt twenty-one succeeds
merely because attempts one through twenty were described more eloquently.

Canonical rendered proposal:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf`

Current rendered PDF status:

- Compiles successfully.
- `pdfinfo` reports 159 pages.
- Extracted text refreshed at `rendered_artifact/ai_junior_pi_full_proposal_v0.txt`.
- Final LaTeX log scan found only underfull bibliography URL lines.
- No undefined citations, fatal errors, overfull boxes, missing references, or remaining `\footnote{...}` commands were found in the canonical proposal and repaired includes.

## What CS69 Changed

CS69 closed two reviewer-facing problems.

First, the new scholarly literature references now use normal academic citation form:

- CS68 root-cause references were converted to `\cite{...}`.
- Main prior-art/tool-survey references were also converted from footnotes to `\cite{...}`.
- `ai_junior_pi_full_proposal_v0.tex` now ends with a `thebibliography` section.

Second, the proposal now has a direct answer to the skeptical question:

> Why should the twenty-first attempt work after repeated failures?

The new post-case-study section is:

`Why The Twenty-First Attempt Is Different`

It appears after `Case Study Synthesis: The Missing Composition Layer`. It explains six recurring failure
families:

1. candidate branch becomes "the model";
2. witness becomes authority;
3. green check becomes permission;
4. helpfulness smuggles in a forbidden side effect;
5. phase close becomes goal close;
6. polished prose replaces reader usability.

Each family now states:

- observed agent behavior;
- plausible agent-loop mechanism;
- why prior prose/reset/review repairs failed;
- AI Junior PI design intervention;
- concrete benchmark trap.

The key bridge paragraph now states that attempts one through twenty did not fail because the problem was
unrecognized. They failed because recognition stayed in prose while authority remained with the same agent
behavior that caused the failure.

## Claude Review

Claude read-only review returned:

```text
ACCEPT_WITH_LIMITS
```

Review record:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs69_academic_citation_agent_mechanism_claude_review_result_2026_06_29.md`

Same-artifact repairs after review:

- Replaced distracting rhetorical uses of "footnote" with "cautionary aside", "margin note", and "side comment".
- Tightened the opening so safe-supervision-interval extension is framed as the prototype target and held-out evaluation criterion.
- Added the attempts-one-through-twenty authority-transfer paragraph.
- Declined Claude's table suggestion because the proposal has repeatedly failed by becoming too ledger-like; the repair stayed prose-first.

## Plan State

CS69 plan:

`docs/plans/ai_junior_pi_cs69_academic_citation_and_agent_mechanism_repair_plan_2026-06-29.md`

CS69 close record:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs69_academic_citation_agent_mechanism_repair_close_record_2026_06_29.md`

Master plan row:

- `0.864O` is completed with limits.
- `0.864P / CS70` is the next proposal frontier.

## Non-Claims

This is proposal/build-spec work only.

Do not claim:

- final proposal readiness;
- funding readiness;
- product capability;
- benchmark win;
- implementation readiness;
- BGS correctness;
- runtime/model-file authorization;
- `.mod` or YAML authorization;
- unsupervised autonomy.

## Recommended Next Frontier

The next serious frontier is CS70:

1. Run a full-draft target-reader / panel persona review and same-document repair; or
2. Build a separate prototype/benchmark fixture package as supplementary evidence.

The stronger path is likely to create the prototype/benchmark fixture package next, because the proposal
now says the twenty-first attempt differs through blocked actions, absent forbidden artifacts, restart
inheritance, and benchmark traps. The most persuasive next evidence is therefore not another prettier
paragraph. It is a small inspectable fixture package showing the claimed transition.

Any next plan should preserve the CS69 lesson: recognition in prose is not enough. The next artifact must
show where authority moves out of the model's fluent text and into enforceable state, gates, wrappers, and
tests.
