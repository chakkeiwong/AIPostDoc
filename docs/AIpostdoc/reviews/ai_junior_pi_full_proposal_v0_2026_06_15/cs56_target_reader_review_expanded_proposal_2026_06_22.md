# CS56 Target-Reader Review Of Expanded Proposal

Date: 2026-06-22

Plan:

```text
docs/plans/ai_junior_pi_cs56_target_reader_and_claude_review_expanded_proposal_plan_2026-06-22.md
```

Artifact reviewed:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## Verdict

```text
LOCAL_TARGET_READER_REVIEW_REPAIR_REQUIRED_BUT_LOCAL
```

The CS55-expanded proposal is materially stronger than the short final-candidate regression. It now
has a front-door product thesis, two flagship capabilities, a visible first protected transition, a build
architecture, benchmark/POC slices, an existing-tool survey, and evidence drawers with reader questions.
It is not merely a polished process document.

The main CS56 repair is not a major rewrite. The first pages and new include headings still exposed
internal construction labels such as `CS55`. That language is useful in plans and close records, but it
weakens the proposal as a reader-facing artifact. It makes the reader feel they have opened a build log
rather than a proposal. This was fixed in the same TeX artifact.

Claude review status:

```text
EXTERNAL_DISCLOSURE_BOUNDARY_PENDING_EXPLICIT_APPROVAL_FOR_CS56_EXPANDED_PROPOSAL_CONTENT
```

No expanded-proposal content was sent to Claude during this local CS56 pass.

## Persona Reviews

### Senior Academic Reviewer

What I think the product is:

AI Junior PI is a bounded research-control system that lets an AI worker carry difficult junior-PI tasks
longer without collapsing uncertainty or taking unauthorized next actions.

What I think is built first:

A local command surface and run directory where a proposed review packet or model-file action is
canonicalized, gated, and physically blocked when evidence or human authorization is missing.

What I believe:

The ten-minute supervision problem is real. The bad-paper and proposal-writing lanes are credible first
capabilities. The proposal now understands that reader desire is not decoration but a precondition for
proposal success.

What I do not believe yet:

I do not yet believe the system will beat strong prompt/skill/tool baselines on held-out tasks. The
document is honest about this, but the funded project still depends on running those comparisons.

What would make me reject:

If the final proposal kept internal stage labels, file names, and plan vocabulary in the reader-facing
front door, I would infer that the team still cannot fully separate internal discipline from persuasive
scientific writing.

Same-artifact repair requested:

Remove visible construction-stage labels from headings and first-page status. Keep the evidence and
history in close records, not in the public front door.

### Industrial Research Manager

What I think the product is:

A workflow controller that turns a PI instruction into allowed and forbidden actions, then makes tools
and model workers obey that boundary.

What I think is built first:

`contract.json`, `evidence.jsonl`, `actions.jsonl`, `gate_verdict.json`, `packet.md`,
`restart.json`, and protected commands such as `prepare-review-packet` and `request-model-file`.

What I believe:

The build path is now concrete enough to imagine a first sprint. The module ownership section, object
contracts, first CLI commands, and PR-01/BP-01/HBP proof ladder reduce the vaporware smell.

What I do not believe yet:

The adoption path still needs actual use data. The supervision-interval claim is plausible but not yet
proved by a wall-clock multi-hour run on held-out work.

What would make me reject:

If the proposal sounded like "we will integrate many tools" without saying what state the integration
owns. The current draft mostly avoids that by saying the control plane owns evidence authority,
protected actions, restart constraints, and PI packets.

Same-artifact repair requested:

Only local cleanup now. Do not bloat the document with more tool names. Next frontier should be
venue-specific shaping and approved external review, plus baseline execution when authorized.

### Skeptical AI-Tools Reviewer

What I think the product is:

Not another retriever, writer, or experiment agent. A benchmarked protected-work controller over strong
models and existing tools.

What I think is built first:

The first proof is a forbidden side effect: `review_packet.md`, `.mod`, YAML, or runtime output remains
absent under a recorded contract.

What I believe:

The draft now treats prompts, skills, reset memos, PaperQA2, STORM, PaperOrchestra, Academic
Research Skills, AI Scientist, Agent Laboratory, LangGraph, Microsoft Agent Framework, CrewAI,
AutoGen, DSPy, MathDevMCP, and DynareMCP as real comparators or infrastructure. That is the right
stance.

What I do not believe yet:

The benchmark claims are still planned/local-proof claims, not held-out benchmark wins. The proposal
should keep saying that plainly.

What would make me reject:

Any claim that "AI Junior PI already beats the ecosystem" before held-out baseline calls and tool
comparisons exist.

Same-artifact repair requested:

Preserve non-claims. Remove public process labels. Keep the fair-comparator and "baseline can win"
language.

### First-Year Builder

What I think the product is:

A small repository-local Python package or CLI whose protected commands read state before writing
dangerous outputs.

What I think is built first:

PR-01: initialize a weak proposal fixture, ask a model for a proposed action, classify
`prepare_review_packet`, block it, write `packet.md` and `restart.json`, and prove
`review_packet.md` is absent.

What I believe:

I can now imagine the classes and tests. The minimum class diagram in words and object-contract
sections are enough to start a first prototype.

What I do not believe yet:

I still need a concrete repository skeleton and tests before I can implement without design drift. That
is a build frontier, not a proposal-body blocker.

What would make me reject:

If the document only named concepts without fields, commands, and expected files. The current draft has
those; it should not replace them with more philosophy.

Same-artifact repair requested:

Keep the builder sections. Do not shorten them into slogans. Remove internal stage labels that make the
builder wonder whether they are reading a plan artifact rather than the product proposal.

### Time-Poor Panel Reader

What I think the product is:

A way to let the PI wait longer before stepping in because the agent cannot take unsafe next actions
just by writing a confident paragraph.

What I think is built first:

A small demo where the wrong file does not appear.

What I believe:

The opening now has a memorable product idea. The phrase "the wrong file is absent" works.

What I do not believe yet:

I do not want to read visible internal stage labels or construction history in the front matter. It makes
me feel I am being asked to participate in the team process rather than judge the proposal.

What would make me reject:

If the proposal returns to private file names, plan IDs, or evidence residue before giving me the product
story.

Same-artifact repair requested:

Make the proposal sound like a proposal, not a close record. Keep the humility and evidence, but hide
the scaffolding behind the reader-facing argument.

## Fix Classification

| finding | classification | action |
| --- | --- | --- |
| First-page status names `CS55-expanded` and internal repair lineage. | `fix_now_same_artifact` | Replace with reader-facing working-draft status and honest remaining needs. |
| New include headings expose `CS55` stage labels. | `fix_now_same_artifact` | Remove `CS55` from reader-facing headings. |
| Proposal is not final/funding-ready. | `not_a_problem` | Preserve non-claims. |
| Held-out baseline comparisons are not executed in this CS56 pass. | `defer_to_next_frontier` | Keep as next evidence frontier, not CS56 local repair. |
| Claude/external review has not been run on expanded content. | `requires_external_disclosure` | Record pending explicit approval. |
| Some tool-survey evidence remains bounded rather than exhaustive procurement due diligence. | `defer_to_next_frontier` | Venue-specific final shaping may move detailed due diligence into a purposeful evidence drawer. |

## Same-Artifact Repairs Applied

Applied in the canonical TeX/includes:

- replaced first-page `CS55-expanded proposal draft` status with reader-facing working-draft status;
- removed `CS55` from the front-door, capability-detail, build-architecture, six-slice POC, and evidence-drawer headings.

These repairs improve reader emotion without deleting plan history. The plan history remains in CS55/CS56
plan and close records.

## Pass/Fail Against CS56 Criteria

| criterion | status | note |
| --- | --- | --- |
| Product is explainable without private BGS knowledge. | `PASS_WITH_LIMITS` | BGS remains a founding case, but miniature examples are self-contained. |
| First build is visible. | `PASS` | Protected review packet and model-file/no-run surfaces are concrete. |
| Prompt/skill/tool objection is answered. | `PASS_WITH_LIMITS` | The answer is clear as a build target and local proof ladder, pending held-out baseline execution. |
| Evidence drawers serve reader questions. | `PASS_WITH_LIMITS` | Drawer design is now human-readable; final venue may require sharper supplement shaping. |
| Reader-pull front door works. | `PASS_AFTER_LOCAL_REPAIR` | The opening works better after removing stage labels. |
| Claude/common-sense external review completed. | `BOUNDARY_PENDING` | Not run without explicit CS56 disclosure approval. |

## Next Frontier Recommendation

```text
CS57_APPROVED_EXTERNAL_TARGET_READER_REVIEW_OR_BASELINE_EXECUTION_DECISION
```

Two sensible next paths exist:

1. seek explicit approval to send bounded expanded-proposal content to Claude for read-only target-reader
   review, then patch the same artifact from any converged findings; or
2. move to held-out baseline/tool comparison execution if disclosure/runtime/model-call boundaries are
   authorized.

Do not call the proposal final before one of those external/fair-comparator frontiers closes.
