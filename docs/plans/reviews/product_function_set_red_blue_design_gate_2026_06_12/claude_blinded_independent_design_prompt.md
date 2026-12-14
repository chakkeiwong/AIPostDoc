# Claude Prompt: Blinded Independent AI-Research Workbench Function Design

READ-ONLY DESIGN REVIEW ONLY.

Do not edit files, run commands, inspect repository files, certify product capability, or authorize
implementation/build/funding/panel/scientific/runtime/model-file boundaries.

You are being asked to design independently. Do not assume the requester already has the right
function list.

Problem:

A research group wants to build an "AI-PostDoc Workbench": a tool that helps a PI or senior
research lead supervise AI agents doing serious research/proposal/document work across long
sessions. The key failure is not merely bad writing. The key failure is that an AI agent can produce
a polished artifact that makes the wrong next action look responsible. The Workbench should help
preserve the human decision, prevent overclaiming, handle restarts, surface blockers, repair
fixable plan drift, and stop at real human/scientific/runtime boundaries.

The skeptical reviewer says:

```text
Isn't this just Claude plus a templated prompt, a skill file, and a checklist?
```

Task:

Design the minimal-but-sufficient set of product functions such a Workbench should have for a first
proposal/MVP. Do not write marketing prose. Produce a design decision artifact.

For each proposed function, give:

```text
function name
plain-language job
input from human/agent
output artifact/state
failure mode it prevents
why prompt/skill/checklist alone is insufficient
minimal acceptance gate
whether it is core MVP, near-MVP, or later
```

Then provide:

```text
function grouping or architecture
which functions could be merged
which functions are often missing in naive designs
red-team critique of your own list
final recommended minimal set
```

Review personas:

```text
skeptical senior professor
senior industrial practitioner
hostile anti-hype reviewer
builder/technical lead
proposal/product coach
```

End with one verdict:

```text
BLINDED_FUNCTION_DESIGN_COMPLETE
BLINDED_FUNCTION_DESIGN_UNCERTAIN_NEEDS_MORE_SOURCE_COMPARISON
```
