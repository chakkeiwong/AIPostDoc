# Claude Reader-Desire Review Prompt

You are a read-only reviewer. Do not edit files. Review only the rendered proposal text and the
short context below.

Target artifact:

```text
docs/AIpostdoc/reviews/soul_forward_russian_doll_proposal_2026_06_11/rendered_artifact/ai_postdoc_workbench_soul_forward_proposal.txt
```

Context:

The user is a senior professor and industrial practitioner. They rejected a prior table-heavy
Russian-doll proposal as hard to understand and purposeless, while saying the earlier 12-page
proposal and humorous "Checkbox Opera" note were much better. The requested repair is a
soul-forward Russian-doll proposal: professional, memorable, emotionally persuasive, candid about
failure, and still technically honest. The first gate is whether a serious human reader wants to
turn the next page.

Review target:

```text
WILL_THE_READER_KEEP_READING_GATE
```

Personas:

1. skeptical senior professor;
2. senior industrial practitioner;
3. funder/panel reviewer;
4. builder/technical lead;
5. hostile anti-hype reviewer.

For each persona answer:

- Would you keep reading after the first page?
- Where, if anywhere, did you want to stop?
- What line or idea stuck?
- What is the proposal asking the reader to do?
- Does the Russian-doll structure feel human and purposeful, or still like governance residue?
- What is the strongest reason to approve one bounded next frontier?
- What is the strongest reason to reject or repair before using this as the meeting artifact?

Then give a top-level verdict using exactly one of:

```text
ACCEPT_SOUL_FORWARD_PROPOSAL_FOR_PI_MEETING
ACCEPT_WITH_REPAIRS_SOUL_FORWARD_PROPOSAL
BLOCK_READER_WOULD_NOT_KEEP_READING
```

Required checks:

- opening contains memorable/humorous humility without undermining competence;
- proposal preserves product/BGS/funding/implementation/thesis/runtime non-claims;
- evidence is introduced by reader purpose rather than dense tables;
- reader can identify one bounded next action;
- prior table-heavy Russian-doll artifact is demoted to support/due-diligence evidence, not treated
  as the lead proposal;
- no claim of product capability, proposal acceptance, funding readiness, implementation readiness,
  BGS correctness, `.mod`/YAML authorization, pydsge/Dynare runtime readiness, or unsupervised
  autonomy.

Keep the review concise but concrete. Quote at most short phrases.

