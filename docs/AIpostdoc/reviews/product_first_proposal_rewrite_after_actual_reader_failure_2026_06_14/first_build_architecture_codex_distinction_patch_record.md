# First-Build Architecture And Codex-Distinction Patch Record

Date: 2026-06-14

Plan row: 0.859BL first-build architecture and direct-Codex distinction repair

## Trigger

The actual target reader identified that the proposal still lacked enough detail about what is being
built and how it is built. The phrase "local CLI/library" was too vague. A skeptical reviewer could
reasonably ask whether the Workbench is just a simple Python function that passes a text file to
Codex and returns the agent output, or merely a nicer interface to Codex.

## Skeptical Patch Audit

The repair needed to answer four questions in the live proposal body:

- What components are in the first build?
- Which component owns state and authority?
- How is Codex used without becoming the authority for the next action?
- How does this differ from directly asking Codex with a better prompt?

The repair had to avoid claiming implementation readiness, product capability, or sprint
authorization.

## Patch Applied

Patched:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

Replaced the vague first-build statement with a concrete first-build architecture:

```text
The First Build, In Builder Language
```

The section names seven parts:

- State store
- Action classifier
- Validator
- Agent adapter
- Gatekeeper
- Output writer
- Protected-tool wrapper

It also gives a day-one command sketch:

```text
workbench check abstract.md --decision internal-review-readiness
```

Added:

```text
How This Differs From Using Codex Directly
```

The section states that direct Codex use is a conversation with a powerful worker, while Workbench
use is a controlled workflow around that worker. Codex may inspect, draft, or propose a next action,
but Workbench owns the contract, evidence state, forbidden actions, restart boundary, validation,
and transition verdict.

Key reader-facing sentence added:

```text
So the first build is not a Python function that passes a text file to Codex and returns Codex's
output. It is a small controller that uses Codex as one worker inside a stateful action-control
loop.
```

## Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_six_primitives_proposal.tex
pdftotext ai_postdoc_workbench_six_primitives_proposal.pdf ai_postdoc_workbench_six_primitives_proposal.txt
pdfinfo ai_postdoc_workbench_six_primitives_proposal.pdf
rg first-build/Codex-distinction phrases in TeX and extracted text
```

Results:

- PDF build passed.
- Extracted text refreshed.
- PDF is now 21 pages.
- `The First Build, In Builder Language` appears in TeX and extracted text.
- `How This Differs From Using Codex Directly` appears in TeX and extracted text.
- The extracted text contains the seven-part architecture, day-one command sketch, and explicit
  non-wrapper/direct-Codex distinction.

## Verdict

```text
CLOSED_PASS_FIRST_BUILD_ARCHITECTURE_CODEX_DISTINCTION_REPAIR_WITH_LIMITS
```

This repair makes the first build materially more inspectable and answers why the Workbench is not
merely direct Codex usage with a better prompt. It does not certify product capability,
implementation readiness, proposal acceptance, funding readiness, thesis progress, BGS
correctness, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy.
