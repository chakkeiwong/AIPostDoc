# User Job To Be Done

Date: 2026-06-13

Artifact:

```text
user_job_to_be_done.md
```

## Unit Contract

Explain the human job in ordinary language and map it to the six primitives. The artifact must make
clear why a reusable prompt or skill file is not enough.

## Primary User

A PI or senior research lead is supervising AI-assisted work across sessions. The AI agent produces
competent prose and careful reviews, but the PI still has to decide what the artifact actually
authorizes.

## Job Statement

```text
When an AI agent produces or resumes a serious research artifact, help me know what action is
actually authorized, what remains forbidden, and where the next session must restart, so I do not
spend my attention rediscovering the same boundary.
```

## Pain In Human Terms

The PI's problem is not that the agent forgets to write caveats. The agent often writes caveats
beautifully. The pain is that caveats do not reliably control the next action.

A grant abstract can say feasibility is thin and still recommend internal review. A no-run
research packet can say it is not runtime evidence and still drift toward runtime debugging. A reset
memo can summarize what happened and still leave the next worker free to restart in the wrong room.

## Desired Outcome

The user wants a small, inspectable packet that answers:

- What decision was this artifact supposed to answer?
- What claims and actions are authorized?
- What stronger claims and actions remain forbidden?
- Is the artifact blocked, repairable, or ready for a human decision?
- What exactly should the next session inherit?

## Six-Primitives Mapping

| user need | primitive |
| --- | --- |
| "What was this work allowed to decide?" | Contract Register |
| "What may we claim or do from this evidence?" | Decision Boundary And Claim Gate |
| "Where should the next session restart?" | Durable State And Handoff Ledger |
| "Can this be repaired locally, or is it a true human/scientific blocker?" | Drift / Blocker Analyzer And Safe Repair Loop |
| "What decision do you need from me?" | Human Decision Inbox |
| "How do I know this is more than a nice story?" | Evaluation And Negative-Control Fixture Support |

## Prompt/Skill Baseline

A strong prompt or skill file can ask the model to:

- restate the objective;
- list blockers;
- preserve non-claims;
- write a reset memo;
- ask for human review;
- create examples.

That baseline is useful and should be tried. It fails when the output sentence and the allowed next
action disagree. Workbench adds typed state, transition checks, forbidden-action enforcement, saved
frontiers, and fixtures that reject polite but unauthorized recommendations.

## First User Story

```text
As a PI, I give the Workbench a weak grant abstract and ask if it is ready for internal review.
The Workbench creates a contract for readiness diagnosis, detects that missing specific aims and
feasibility evidence block internal review, refuses to authorize the packet, writes the allowed
repair frontier, and saves a restart object that forbids internal-review submission until the
missing evidence is repaired.
```

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| primary user concrete | PASS |
| job statement present | PASS |
| pain stated without jargon | PASS |
| desired outcome concrete | PASS |
| six primitives mapped to user needs | PASS |
| prompt/skill baseline acknowledged | PASS |
| nontrivial difference stated | PASS |

## Final Verdict

```text
PASS
```

This is a user/job artifact only. It does not claim product capability, implementation readiness,
funding readiness, proposal acceptance, thesis progress, BGS correctness, runtime/model-file
authorization, `.mod`/YAML authorization, or unsupervised autonomy.
