# Context, Harness, And Loop Engineering Vocabulary Note

Date: 2026-06-12

Status: bounded proposal-vocabulary research note

## Question

Should the AI-PostDoc Workbench proposal integrate the three concepts:

```text
context engineering
harness engineering
loop engineering
```

Short answer:

```text
YES, but with careful labels.
```

Use `context engineering` as an externally recognized term. Use `harness engineering` as a
defensible product-design term grounded in agent-computer interfaces, tool boundaries, execution
state, permissions, and validators. Use `loop engineering` as our own plain professional name for
the repair/review/continue/stop control cycle that serious research agents need.

Do not present all three as equally established public fields. That would sound like buzzword
stacking. The stronger claim is humbler and more persuasive:

```text
Prompting tells the agent what to do once.
Context engineering shapes what the agent can see and carry forward.
Harness engineering shapes what the agent can do, record, validate, and refuse.
Loop engineering shapes how the agent reviews, repairs, continues, and stops.
```

## Sources Inspected

### LangChain: Context Engineering

Source:

```text
https://www.langchain.com/blog/context-engineering-for-agents
```

LangChain frames context engineering for agents as managing what enters the context window at each
step of an agent trajectory. The useful proposal point is that agent context is not merely a longer
prompt. It includes instructions, knowledge, memories, tool feedback, scratchpads, and strategies
for writing, selecting, compressing, and isolating context.

Implication for AI-PostDoc:

```text
Context engineering is the right public phrase for the Workbench's restart memory, source packets,
decision contracts, forbidden-action records, and meeting packets.
```

But the proposal should not stop there. A reviewer can reasonably say: "I can put those in a skill
file or a better prompt." That is why context engineering is necessary but not sufficient.

### Anthropic: Building Effective Agents

Source:

```text
https://www.anthropic.com/engineering/building-effective-agents
```

Anthropic distinguishes predefined workflows from more autonomous agents, emphasizes simple
composable patterns, programmatic gates in prompt chains, evaluator-optimizer loops, tool feedback,
human checkpoints, stopping conditions, sandboxed testing, and careful agent-computer interface
design.

Implication for AI-PostDoc:

```text
The public agent-building vocabulary already supports the idea that reliable agents need more than
prompts: tools, memory, gates, evaluation, feedback, human checkpoints, and stop conditions matter.
```

This directly supports our visible gated execution mode and automatic phase-handoff kernel. The
Workbench should present those as concrete product machinery rather than as personality traits of a
well-instructed model.

### LangGraph: Persistence And Interrupts

Sources:

```text
https://docs.langchain.com/oss/python/langgraph/persistence
https://docs.langchain.com/oss/python/langgraph/interrupts
```

LangGraph's persistence layer records graph state through checkpointers and stores. Its interrupt
mechanism pauses execution, saves state, waits for human input, and resumes from the same thread.

Implication for AI-PostDoc:

```text
Restart memory is not just a reset memo. The nontrivial object is a resumable state cursor with
known allowed actions, blocked actions, evidence, and unresolved decision boundaries.
```

A reset memo is a human-readable carrier. The Workbench claim must be about state that can constrain
the next transition.

### SWE-agent: Agent-Computer Interfaces

Source:

```text
https://arxiv.org/abs/2405.15793
```

The SWE-agent paper argues that language-model agents are end users with their own needs and that
agent-computer interface design affects performance. Its custom interface improves file editing,
repository navigation, and test execution behavior.

Implication for AI-PostDoc:

```text
Harness engineering is a reasonable name for the Workbench layer that designs the agent's
environment: tools, state objects, permissions, file contracts, validators, review records, and
refusal conditions.
```

We should not claim "harness engineering" is already a settled academic term. We can claim it is
our design term for a real engineering problem: the agent behaves differently depending on the
interface, tools, state, and checks wrapped around it.

## Recommendation

Integrate the concepts, but not as a slogan wall. The proposal should introduce them through a
painful human example.

Suggested order:

```text
1. Start with a reader-recognizable failure.
2. Explain why a better prompt or skill file helps but does not solve it.
3. Introduce the three-part Workbench answer.
4. Tie each concept to a concrete product function.
5. Show one self-contained failure fixture where prompt/skill baseline breaks.
```

The best proposal sentence is:

```text
AI-PostDoc Workbench is not merely prompt engineering for research agents. It is context, harness,
and loop engineering for work where the agent must remember evidence, obey boundaries, repair its
own stale plans, and stop where human judgment begins.
```

## Anti-Jargon Discipline

These terms help only if each one earns its place by answering a different reviewer objection.

Use this rule:

```text
No term may appear before the reader has seen the failure it names.
No term may appear without a plain-language definition nearby.
No term may be used as proof that the product is nontrivial.
The proof must be the failure fixture, state transition, refusal rule, or repair behavior.
```

The proposal should avoid a grand heading like:

```text
The New Science Of Context, Harness, And Loop Engineering
```

That invites skepticism. A better heading is:

```text
Why Better Prompts Are Not Enough
```

Then the three terms can arrive as a relief:

```text
The missing layer has three parts. The agent needs the right context, a safe harness, and a repair
loop that knows when to continue and when to stop.
```

This is more persuasive because it starts from a pain the reviewer recognizes, not from a label the
reviewer has to accept.

## Mapping To Workbench Functions

| concept | plain meaning | Workbench functions | nontrivial gate |
| --- | --- | --- | --- |
| context engineering | what the agent can see, remember, retrieve, compress, and carry forward | restart memory, decision contracts, source packets, meeting packets | context must preserve evidence, forbidden actions, and current decision boundaries across sessions |
| harness engineering | what the agent can do and what state/checks surround each action | tool boundaries, file contracts, validators, permissions, review roles, claim guards | invalid transitions are refused, not merely warned about in prose |
| loop engineering | how the agent cycles through execution, review, repair, and continuation | visible gated execution, fixable blocker routine, automatic phase handoff, Claude read-only review | the loop continues through safe work, repairs fixable blockers, and stops only at real human/runtime/source-evidence boundaries |

The table is for internal design. In the proposal body, translate it into prose. A reader should not
feel they are being asked to admire architecture before knowing why it matters.

## Reviewer Skepticism To Defuse

### "Isn't context engineering just a bigger prompt?"

Answer:

```text
A bigger prompt can include more reminders. Workbench context has to survive turns, artifacts,
handoffs, and restarts. It records not only what was said, but what the current evidence permits and
what it still forbids.
```

Self-contained example:

```text
A proposal abstract says "ready for internal review" because a prior session wrote a polished
summary. The restart packet must preserve that the feasibility evidence is still missing, so the
next session cannot treat polish as approval.
```

### "Isn't harness engineering just tools plus permissions?"

Answer:

```text
Tools and permissions are the visible hardware of the harness. The product value is in how they are
bound to state, evidence, review roles, and refusal conditions.
```

Self-contained example:

```text
A skill file tells the agent to ask for Claude review. The harness must also know that Claude is
read-only, that Claude acceptance cannot authorize funding readiness, and that a phase cannot
advance if the required evidence artifact is absent.
```

### "Isn't loop engineering just telling the model to iterate?"

Answer:

```text
Iteration is easy. Useful iteration is hard because the loop must know what counts as repair, when
to rerun focused checks, when to stop after repeated failure, and which boundaries cannot be crossed
by another round of model confidence.
```

Self-contained example:

```text
An agent discovers that the current plan points to a stale artifact. A prompt may apologize or ask
the user. The Workbench loop writes a blocker plan, gets read-only review if material, patches the
plan visibly, reruns the focused check, writes a blocker result, and continues only if the repair
converges.
```

## Proposal-Ready Paragraph

AI-PostDoc Workbench is built around three kinds of engineering that ordinary prompting leaves too
fragile. Context engineering controls what the agent can see and carry forward: evidence, decisions,
source packets, unresolved blockers, and forbidden claims. Harness engineering controls the
environment around the agent: tools, permissions, state objects, validators, review roles, and
refusal rules. Loop engineering controls the cycle by which work actually improves: precheck,
execute, assess, repair, review, rerun focused checks, hand off, continue, or stop. A prompt can ask
for these behaviors. A Workbench must make them visible, testable, and hard to bypass.

## Product Integration

Recommended proposal placement:

```text
Layer 1, after the concrete product functions are introduced.
```

Use the vocabulary as a unifying frame for functions already planned:

```text
Decision Contract                -> context + harness
Artifact Diagnosis               -> harness + loop
Same-Artifact Repair             -> loop
Restart Memory                   -> context + harness
Fixable Blocker Routine          -> loop
Claim Boundary Guard             -> harness
Meeting Packet                   -> context
Evaluation / Proof Fixture Pack  -> harness + loop
Visible Gated Execution Mode     -> harness + loop
Automatic Phase-Handoff Kernel   -> loop + context
```

This should become a short proposal subsection, not a separate manifesto. The reader should feel:

```text
Ah, this gives names to failures I have lived through.
```

## Common-Sense Verdict

Integrate the frame, but lightly.

The three concepts are useful because they separate three things that reviewers often collapse:

```text
better instructions
better operating environment
better recovery cycle
```

The danger is that the proposal starts sounding like it is selling terminology rather than a
Workbench. The remedy is simple: every time the proposal uses one of the terms, attach it to a
concrete action that a prompt alone cannot reliably enforce.

Recommended phrase budget in the main proposal:

```text
one short subsection
one memorable sentence
one self-contained example
one return to the product functions
```

Do not make this the whole proposal. Make it the spine that lets the product functions make sense.

## Non-Claims

This note does not certify:

```text
product capability
implementation readiness
proposal acceptance
funding readiness
panel readiness
thesis progress
BGS correctness
runtime/model-file authorization
unsupervised autonomy
```

It only recommends proposal vocabulary and product framing.
