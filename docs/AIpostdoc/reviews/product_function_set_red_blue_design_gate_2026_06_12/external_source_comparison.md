# External Source Comparison For Workbench Function Set

Date: 2026-06-12

Status: bounded source comparison, not product validation

## Question

Do public agent/workflow systems suggest that the proposed Workbench functions correspond to real
hard parts, or do they look like a random prompt-generated list?

## Sources Used

### Anthropic: Building Effective Agents

Source:

```text
https://www.anthropic.com/engineering/building-effective-agents
```

Relevant categories:

```text
workflows versus agents
prompt chaining
programmatic checks/gates
routing
evaluator-optimizer loops
human checkpoints
tool design and agent-computer interfaces
stopping conditions
```

Design implication:

```text
Workbench needs a contract/gate layer, a repair/evaluation loop, tool/interface constraints, and
human checkpoint packaging. This supports Decision Contract, Claim Boundary Guard, Fixable Blocker
Routine, Evaluation/Proof Fixture Support, and Meeting Packet/Human Decision Inbox.
```

### LangGraph: Persistence And Interrupts

Sources:

```text
https://docs.langchain.com/oss/python/langgraph/persistence
https://docs.langchain.com/oss/python/langgraph/interrupts
```

Relevant categories:

```text
checkpointed state
threads / resumable execution
interrupts for human review or approval
resume after human input
```

Design implication:

```text
Restart Memory should be treated as durable state and handoff, not merely a memo. Human stop/approval
behavior should be explicit, which supports a separate human-decision or meeting-packet endpoint.
```

### OpenAI Agents SDK

Sources:

```text
https://openai.github.io/openai-agents-python/guardrails/
https://openai.github.io/openai-agents-python/handoffs/
https://openai.github.io/openai-agents-python/results/
https://openai.github.io/openai-agents-python/tracing/
```

Relevant categories:

```text
guardrails and tripwires
handoffs with typed data and filters
run results and continuation/resume surfaces
tracing for agent runs, handoffs, tool calls, and guardrails
```

Design implication:

```text
Workbench should make claim/action refusal explicit, should preserve handoff state, and should have
trace or observability as part of meeting/decision evidence. This suggests that the current function
set may hide "Trace / Run Evidence / Observability" inside Meeting Packet and Evaluation, but it
should be named explicitly at least as a supporting primitive.
```

### SWE-agent: Agent-Computer Interfaces

Source:

```text
https://arxiv.org/abs/2405.15793
```

Relevant categories:

```text
agent-computer interface design
tool affordances
repository navigation and file editing environment
tests as feedback
agent behavior shaped by interface
```

Design implication:

```text
Workbench function design should not be described as prompts alone. Harness/interface design is a
real product layer. This supports harness engineering and suggests that tool/action constraints,
state objects, validators, and refusal rules should be visible in the function set.
```

## Current Eight-Function Mapping

| current function | external-source support | concern |
| --- | --- | --- |
| Decision Contract | Anthropic programmatic gates, workflow decomposition | strong but name may be too document-like; "Contract Register" is more architectural |
| Artifact Diagnosis | evaluator/checking loops, guardrails | overlaps with Drift/Blocker Analyzer |
| Same-Artifact Repair | evaluator-optimizer and repair loops | may be a repair-loop behavior rather than a top-level product function |
| Restart Memory | LangGraph persistence/resume, Agents result continuation | strong; should be renamed toward Durable State/Handoff |
| Fixable Blocker Routine | human checkpoints, interrupts, repair loops | strong; overlaps with Drift/Repair Engine |
| Claim Boundary Guard | guardrails/tripwires, authority boundaries | strong; should merge claim/evidence/authority gate |
| Meeting Packet | human checkpoints, handoffs, decision cards | strong as human-facing endpoint, but should be "Human Decision Packet/Inbox" |
| Evaluation / Proof Fixture Support | evaluator-optimizer, tests, guardrails/tracing | strong but should include negative controls and trace evidence |

## Missing Or Under-Named Categories

### Trace / Run Evidence / Observability

Public agent systems increasingly expose traces, handoffs, tool calls, guardrail results, and run
results. The current list has evidence and meeting packet support, but a reviewer may ask where the
observable trail lives.

Recommendation:

```text
Do not add a huge new proposal function yet. Add "Trace and Evidence Ledger" or fold it explicitly
into Evaluation / Proof Fixture Support and Meeting Packet.
```

### Negative-Control / Prior-Failure Memory

The Workbench story itself depends on prior failures: table-heavy proposals, wrong restarts, stale
plans, and overclaims. The current list mentions proof fixtures but does not clearly name the memory
of known bad patterns.

Recommendation:

```text
Add as a near-MVP/supporting function, or make it an explicit part of Evaluation / Proof Fixture
Support.
```

### Multi-Agent Dissent

The current process uses Claude/common-sense review, but the product function list does not expose
structured disagreement preservation.

Recommendation:

```text
Defer for MVP, but mention as due-diligence/next-layer capability under review/dissent handling.
```

## External Comparison Verdict

```text
EXTERNAL_COMPARISON_SUPPORTS_CORE_SET_WITH_REPAIRS
```

The current eight functions are not random. They correspond to real public hard parts: contracts,
state, boundaries, guardrails, handoffs, human checkpoints, repair/evaluation loops, and interface
design.

However, the current set should probably be reframed around fewer architectural primitives, with
the eight proposal functions presented as human-facing capabilities or examples. The strongest
repair is:

```text
keep the human-readable eight for proposal accessibility;
add an architectural condensation of five core primitives;
make trace/evidence and negative controls explicit;
rename Meeting Packet toward Human Decision Packet;
rename Restart Memory toward Durable Restart/Handoff State.
```

