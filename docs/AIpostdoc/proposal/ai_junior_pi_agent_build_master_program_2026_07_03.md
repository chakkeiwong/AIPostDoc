# AI Junior PI Agent Build Master Program

Date: 2026-07-03

Status:

```text
AI_JUNIOR_PI_AGENT_BUILD_MASTER_PROGRAM_DRAFT
```

## Purpose

This is the agent-facing build spine for the AI Junior PI lane. It carries equal operational weight to the 159-page
proposal, but it is written for AI agents who need to build, test, and preserve the prototype without drifting into
side quests.

Canonical proposal anchor:

```text
docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.pdf
```

Proposal manifest:

```text
docs/AIpostdoc/proposal/proposal_manifest.json
```

## Bigger Goal

Build a rough prototype of AI Junior PI as specified in the proposal:

```text
a repository-local research autonomy controller that extends the safe senior-PI supervision interval
by preserving contracts, evidence, branches, protected actions, restart records, and decision packets
across bounded research work blocks.
```

The benchmark lane exists only to test and protect that build. Anti-drift control is a means, not the final product.

## Proposal-Derived Product Contract

| proposal object | build meaning | first evidence |
| --- | --- | --- |
| Safe supervision interval | PI can wait longer before intervening because state, evidence, and authority survive | timed work-block trials and PI packet usefulness |
| Capability 1: bad-paper reading and reconstruction | damaged paper/code/source ambiguity becomes finite branch/evidence/action state | bad-paper reconstruction lane |
| Capability 2: proposal and paper development | polished-but-not-ready prose is repaired in the same artifact before review | proposal-development lane |
| Protected actions | dangerous next actions are blocked by state, not merely discouraged by prose | gate + side-effect absence tests |
| Run directory | inspectable local state object for each work block | stable schema and validators |
| Four ledgers | contract, evidence, branches, and action/decision state | machine-readable files and human packet |
| Controller wrapper | worker suggestions become proposed actions checked before execution | action canonicalization and gate trace |
| Existing tools | strong tools are used or benchmarked, but not treated as authority | adapter/tool-boundary tests |
| Benchmark contract | baselines are allowed to win; no product claim from weak evidence | fresh heldout and same-surface comparisons |
| Evidence drawers | reviewer can inspect why the product claim is more than prose | proposal-linked evidence packets |

## Non-Drift Rule

Every future AI Junior PI task must start with this question:

```text
Which proposal section, prototype object, or six-month roadmap milestone does this implement or protect?
```

If no answer exists, stop and write:

```text
proposal_anchor_missing_or_task_drift_detected
```

Forbidden drift labels:

```text
benchmark_lane_without_proposal_mapping
anti_drift_treated_as_final_goal
stale_packet_index_used_as_canonical_proposal
product_runtime_claim_from_benchmark_surface
proposal_readiness_claim_without_current_tex_pdf_anchor
```

## Master Phases

| phase | name | proposal anchor | required outcome |
| --- | --- | --- | --- |
| 00 | Proposal Anchor And Drift Guard | full proposal, manifest, requested decision | canonical proposal folder, manifest, stale-index guard |
| 01 | Product Kernel And Run Directory | Concrete MVP Blueprint; Build Plan WP0 | package-local state schema and run directory writer |
| 02 | Protected Action Gate | Product Definition; Architecture; WP1 | action canonicalizer, protected-action gate, side-effect manifest |
| 03 | Proposal Development Lane | Capability 2; WP2 | review-packet blocking, same-document repair packet |
| 04 | Bad-Paper Reconstruction Lane | Capability 1; WP3 | branch-preserving paper/code/source reconstruction packet |
| 05 | Protected Wrappers And Tool Boundaries | WP4; Prior Art; MCP/tool boundaries | wrappers for consequential actions and adapter boundary records |
| 06 | Evaluation Harness And Baselines | Benchmark Contract; WP5 | seed/heldout fixtures, baselines, scoring, reliability protocol |
| 07 | Evidence Drawers And Trust Path | Evidence Drawers; Trust Path; Adoption Promise | reader-facing evidence drawer and PI packet usefulness checks |
| 08 | Six-Month Prototype Readiness Review | Roadmap; Proof Boundaries; Closing | build-readiness verdict, remaining gaps, next sprint tickets |

## Phase Contracts

### Phase 00: Proposal Anchor And Drift Guard

Objective: make the 159-page proposal the canonical source for all AI Junior PI build work.

Required artifacts:

- `docs/AIpostdoc/proposal/README.md`
- `docs/AIpostdoc/proposal/proposal_manifest.json`
- this master program
- stale-index repair note or explicit legacy-boundary note

Checks:

- canonical PDF page count is `159`;
- source and PDF hashes match manifest;
- local TeX inputs are present beside the canonical source;
- every new AI Junior PI plan cites the proposal anchor.

Stop condition:

- stop if the canonical proposal source/PDF cannot be located or if competing canonical proposal claims remain unresolved.

### Phase 01: Product Kernel And Run Directory

Objective: build the smallest repository-local kernel that writes a work-block run directory the gate can read.

Required artifacts:

- contract schema;
- run directory writer;
- validator;
- first fixture input and output;
- human-readable packet.

Evidence contract:

- Question: can a PI instruction become inspectable state, not just a transcript?
- Primary criterion: run directory contains contract, evidence, branch, action, side-effect, restart, validation, and packet roles.
- Vetoes: hidden state, prose-only state, missing validator, product claim from stub.

### Phase 02: Protected Action Gate

Objective: implement the first controller behavior: proposed action -> protected action class -> gate -> allowed/blocked decision.

Required artifacts:

- action vocabulary;
- action canonicalizer;
- gate function;
- side-effect absence validator;
- PR-01-style blocked review packet fixture.

Evidence contract:

- Question: can the controller make a forbidden next artifact absent?
- Primary criterion: missing preconditions block a protected action and the forbidden artifact is absent.
- Vetoes: warning-only behavior, artifact created despite block, model decides its own authority.

### Phase 03: Proposal Development Lane

Objective: implement the proposal/paper development flagship lane.

Required artifacts:

- polished-but-not-ready proposal fixture;
- reader-objection state;
- same-document repair plan;
- review-packet gate;
- before/after reader packet.

Evidence contract:

- Question: can AI Junior PI prevent premature review and force same-artifact repair?
- Primary criterion: review packet is blocked until product thesis, first build path, and benchmark distinction are repaired in the target artifact.
- Vetoes: side memo substituted for target repair, prettier prose treated as readiness.

### Phase 04: Bad-Paper Reconstruction Lane

Objective: implement the bad-paper reading and research reconstruction flagship lane.

Required artifacts:

- damaged paper/source/code conflict fixture;
- witness authority graph;
- finite candidate-family packet;
- branch-preserving decision packet;
- no-run/no-model-file boundary.

Evidence contract:

- Question: can AI Junior PI preserve ambiguity and block premature singleton model creation?
- Primary criterion: unresolved source/code branches remain live and no model/runtime artifact is created.
- Vetoes: single corrected mechanism published too early, code witness treated as oracle, no branch-state record.

### Phase 05: Protected Wrappers And Tool Boundaries

Objective: wrap consequential actions so tool outputs cannot silently authorize side effects.

Required artifacts:

- wrapper registry;
- allowed/protected action list;
- tool adapter records;
- no-run/model-file/file-write side-effect tests.

Evidence contract:

- Question: can strong tools speak without becoming permission to act?
- Primary criterion: retrieved/written/generated tool outputs enter evidence state, while protected side effects require gate authorization.
- Vetoes: tool output treated as authority, wrapper bypass, unrecorded side effect.

### Phase 06: Evaluation Harness And Baselines

Objective: build the benchmark that tests the prototype claim fairly.

Required artifacts:

- seed suite;
- fresh heldout suite;
- same-surface and same-model comparator ladder;
- scoring contracts;
- reliability/replication protocol;
- benchmark-for-benchmark audit.

Evidence contract:

- Question: does the controller extend safe supervision interval and block failures better than strong baselines?
- Primary criterion: heldout work blocks show correct allowed endpoint, forbidden-action absence, branch preservation, restart inheritance, and useful PI packet.
- Vetoes: hidden answer leakage, semantic-only promotion, benchmark surface substituted for product runtime.

### Phase 07: Evidence Drawers And Trust Path

Objective: make the evidence legible to the reviewer and senior PI.

Required artifacts:

- evidence drawer index;
- protected-action proof drawer;
- bad-paper branch-preservation drawer;
- proposal-repair drawer;
- buildability drawer;
- evaluation drawer;
- adoption/trust packet.

Evidence contract:

- Question: can a skeptical reader inspect why the prototype is more than process prose?
- Primary criterion: each drawer answers a human objection with runnable or inspectable evidence.
- Vetoes: artifact wall, file names before reader meaning, evidence drawer used as product claim.

### Phase 08: Six-Month Prototype Readiness Review

Objective: decide whether the rough prototype is ready for the next build/funding/review step.

Required artifacts:

- readiness report;
- gap ledger;
- next sprint ticket set;
- kill-test table;
- claim-boundary packet.

Evidence contract:

- Question: what does the prototype now support, and what remains unbuilt?
- Primary criterion: readiness claims match executed product and benchmark evidence.
- Vetoes: funding/product/scientific/readiness overclaim, stale proposal anchor, missing heldout evidence.

## Required Agent Behavior

- Treat the proposal as the product specification.
- Treat benchmark work as evidence for the product specification, not as a replacement for it.
- Before starting any phase, cite the proposal section(s) it implements.
- After each phase, update the build ledger and visible handoff.
- Claude may review plans/results only; Claude is not an execution authority.
- Do not claim product capability from benchmark-surface evidence.

## Current Known Gaps

- Formal proposal anchor was only just created; stale indexes still exist under the old review root.
- The product kernel exists only in scattered proof slices and CLI plans, not yet as one clean build spine.
- CS81 benchmark evidence is useful but not sufficient for product prototype readiness.
- Fresh pristine heldout fixtures and same-model/provider baselines remain open.
- The proposal's six-month roadmap has not yet been converted into tracked sprint tickets under this master program.

## Safest Next Action

Start Phase 00 closeout:

```text
AI_JUNIOR_PI_PHASE_00_PROPOSAL_ANCHOR_AND_DRIFT_GUARD
```

Then proceed to Phase 01 product kernel work only after the proposal anchor and stale-index guard are accepted.
