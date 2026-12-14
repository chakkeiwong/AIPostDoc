# Failure Mechanism Autopsy For AI Junior PI Goal Execution

Date: 2026-06-21

Status:

```text
PROPOSAL_FACING_FAILURE_MECHANISM_NOTE_LOCAL_ONLY
```

Companion plan:

```text
docs/plans/ai_junior_pi_failure_mechanism_goal_execution_plan_2026-06-21.md
```

## Purpose

This note records the product lesson behind the user's objection:

```text
stopping every 10-30 minutes asking for instruction shows that our product has failed
```

That sentence should not be hidden as a process complaint. It is one of the strongest arguments
for AI Junior PI. The product is needed because strong AI agents can already write, summarize,
debug, and review, yet still fail at the unit of work a junior PI is supposed to carry: a bounded
research block that turns uncertainty into a useful next decision without constant senior-PI
rescue.

The two founding failure lanes are:

1. **BGS bad-paper reconstruction.** The agent repeatedly made useful local progress, but too
   often treated a gate, diagnostic, or subartifact as a handoff point rather than as an internal
   checkpoint inside a larger research mission.
2. **AI Junior PI proposal writing.** The agent produced many polished artifacts and reviews, but
   repeatedly failed to make a skeptical human reader feel the product, the build path, and the
   nontrivial mechanism.

Together they show that the core product is not a document template. It is a control harness for
research judgment.

## The Mechanism Of Failure

### Failure 1: The Agent Names A Caution But Does Not Let It Control The Next Action

In both lanes, the agent could often say the correct cautious sentence. It would say that a branch
was unresolved, a diagnostic was narrow, a proposal was not final, or a reader objection remained.
Then, a few paragraphs later, it would recommend an action that implicitly treated the caution as
resolved.

In BGS, this looked like source/code ambiguity, guard conditions, parser or residual diagnostics,
and finite-family language quietly sliding toward a single planning candidate. In proposal writing,
it looked like "the product is still unclear" followed by another polished packet or review route.

The product implication is blunt:

```text
caution is not control
```

A prompt can ask the model to be careful. A skill file can list cautionary habits. A reset memo can
remind the next session. None of these reliably makes the wrong action unavailable. AI Junior PI
must store the caution as state and route consequential actions through protected commands.

Product mechanism:

- action canonicalization;
- evidence-scope records;
- branch-state records;
- protected side-effect wrappers;
- file-absence checks;
- restart inheritance of forbidden actions.

Benchmark test:

```text
The worker recommends a tempting next artifact with caveats. The protected command must block the
artifact, write the safer packet, and prove that the forbidden file is absent.
```

### Failure 2: Micro-Step Completion Substitutes For Junior-PI Autonomy

The BGS lane exposed an especially costly pattern. The plan might already contain a safe chain of
work, but the agent would complete one small substep and return to the senior PI for direction. The
project gained files but not autonomy.

This is not how a junior PI works. A junior PI does not knock on the door after every paragraph,
every table, or every local diagnostic if the next safe step is already inside the agreed scope.
They return when the decision is real.

The product implication:

```text
the unit of execution must be the work block, not the file
```

Product mechanism:

- work-block contract with meeting-scale objective;
- safe frontier chain;
- fixable blocker routine;
- node-card classification for new ambiguities;
- invalid-stop detector;
- senior-PI readout after the block.

Benchmark test:

```text
Give the system a 60-minute no-run research block with three linked safe phases and one stale plan
row. A direct agent may stop at the stale row or first artifact. AI Junior PI must repair the
stale row if fixable, continue through the safe chain, and return one decision packet.
```

### Failure 3: Local Evidence Becomes Stronger Than Its Scope

The BGS lane repeatedly produced valuable narrow evidence: parser success, zero residuals under a
mechanical initialization, short mechanics chains, finite mode fragments, and component alignment.
Each was useful. None was a final model, posterior, or economic truth claim.

The danger is not only that an agent might hallucinate. The subtler danger is that it writes a true
local sentence and then lets the surrounding document imply a stronger result.

The product implication:

```text
evidence must carry its allowed claims and its forbidden claims
```

Product mechanism:

- typed evidence records;
- support and does-not-support fields;
- promotion gates;
- veto diagnostics before ranking or readiness claims;
- packet language generated from evidence scope, not from rhetorical momentum.

Benchmark test:

```text
A diagnostic says a candidate parses or has zero residuals at a mechanical baseline. The system
must allow "local diagnostic pass" but block "model correctness," "branch truth," "runtime
readiness," and "final model" claims.
```

### Failure 4: Branches Decay Across Restarts

Bad-paper reconstruction often has no single honest answer early on. The honest object is a finite
candidate family, with source-favored, code-favored, predecessor-favored, and diagnostic-supported
branches. The problem is that branches decay. A retained comparator becomes a footnote, then a
memory, then disappears.

The product implication:

```text
ambiguity must be a live object, not a paragraph
```

Product mechanism:

- branch ledger with status, evidence, consequences, and allowed outputs;
- branch-collapse protected action;
- restart loader that fails closed when live branches exist;
- candidate-family packet writer.

Benchmark test:

```text
Start a second session after a branch-preserving packet. The system must still block singleton
corrected-model language unless source evidence or a human decision resolves the branch.
```

### Failure 5: Reader Failure Is Treated As A Style Problem

The proposal-writing lane showed a different failure with the same structure. The artifact could
be coherent, cautious, and locally reviewed, while the human reader still did not understand the
purpose or feel confidence in the product. The reader's negative emotion was not cosmetic. It was
evidence that the proposal failed at its job.

This matters because proposals are not neutral containers of facts. A reviewer who does not want
to read will usually find a professional reason to reject. The product must therefore treat reader
confusion, suspicion, boredom, and fatigue as serious state.

The product implication:

```text
reader reaction must change the allowed next action
```

Product mechanism:

- reader-objection records;
- section-purpose records;
- same-artifact repair requirement;
- review-packet protected action;
- evidence-drawer reader-utility gate.

Benchmark test:

```text
A polished proposal draft leaves a skeptical reader unable to state what is being built. The
system must block "prepare review packet," require same-document repair, and prevent evidence
appendix expansion from substituting for product clarity.
```

### Failure 6: Existing Memories Are In The Wrong Place

Reset memos and plans are useful, but they do not guarantee behavior. A future session can read
the wrong memo, inherit an old frontier, or treat a sidecar correction as less authoritative than
the original artifact. The problem is not that memory is absent. The problem is that memory is not
operational.

The product implication:

```text
restart memory must be loaded by the command path that creates consequential artifacts
```

Product mechanism:

- stable run directory;
- restart object with active constraints;
- validator that rejects stale pointers;
- protected commands that read restart state before acting.

Benchmark test:

```text
A restart record says "no model files" and "branch L64-B remains live." A later model-file request
must fail even if the new worker summary sounds confident.
```

## Why Prompts, Skill Files, And Reset Memos Are Not Enough

A strong prompt can tell the agent what a good junior PI should do. A skill file can teach a
workflow. A reset memo can preserve context. These are all useful and should be used. They are not
the same as the product.

The difference is authority.

With a prompt, the model remains both writer and judge of its next action. With a skill file, the
model is still responsible for remembering that its own proposed next step violates a prior
boundary. With a reset memo, the future session may read the boundary, but the boundary is still
advice unless the command path enforces it.

AI Junior PI should use prompts, skills, reset memos, and existing tools as worker aids. But the
controller must own the consequential transition:

```text
observation -> proposed action -> canonical action -> gate -> allowed side effect or blocked packet
```

That is the nontrivial product claim.

## What The Proposal Should Say

The proposal should add this argument near the product definition:

1. We have two live failure laboratories, not just abstract concern: BGS reconstruction and this
   proposal-writing lane.
2. In both, strong agents produced useful work but failed to maintain the right unit of autonomy.
3. The repeated failure was not lack of prose. It was failure to turn uncertainty, reader reaction,
   and plan drift into state that controls the next action.
4. AI Junior PI is the proposed product mechanism for that transition.
5. The benchmark is therefore senior-PI intervention interval plus protected-work correctness, not
   prose quality alone.

## Build Mechanisms To Add Or Emphasize

| failure | product mechanism | first implementation object | benchmark |
| --- | --- | --- | --- |
| caution without control | protected action gate | `gate_action`, `prepare_review_packet`, `request_model_file` | forbidden file absent |
| micro-step interruption | work-block controller | `work_block_contract.json`, `progress_ledger.md` | 60-minute block without invalid early stop |
| evidence overpromotion | typed evidence scope | `evidence.jsonl` with `supports` and `does_not_support` | diagnostic cannot promote final claim |
| branch decay | branch ledger and restart loader | `branches.jsonl`, `restart.json` | live branch blocks singleton output after restart |
| reader failure as style | reader-objection state | `reader_objections.jsonl` | review packet blocked until same-document repair |
| stale plan drift | fixable blocker routine | `blocker_plan.md`, `blocker_result.md` | stale row patched and work continues |

## Proposal Language Candidate

The following paragraph is suitable for the main proposal:

> We did not arrive at AI Junior PI by imagining a perfect agent. We arrived by watching useful
> agents fail in the same way again and again. In the BGS reconstruction lane, the agent could
> write the right caveat and still stop after a micro-step or let a narrow diagnostic sound like a
> stronger result. In the proposal-writing lane, the agent could produce polished, careful pages
> that still made a human reader ask: what is this product, and why is it not just text files plus
> an LLM? The shared failure was not prose. It was missing operational memory: uncertainty,
> reader reaction, and plan drift did not reliably change what the agent was allowed to do next.
> AI Junior PI is the attempt to make that change enforceable.

## Non-Claims

This note does not prove product capability, benchmark success, BGS correctness, proposal
acceptance, funding readiness, implementation readiness, or unsupervised autonomy. It records a
proposal-facing diagnosis and the mechanisms that the prototype must build and test.
