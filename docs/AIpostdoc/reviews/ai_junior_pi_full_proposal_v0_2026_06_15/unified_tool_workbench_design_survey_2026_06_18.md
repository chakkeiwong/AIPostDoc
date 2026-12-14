# AI PostDoc Unified Tool Workbench: Design-Oriented Survey

Date: 2026-06-18

## Executive Thesis

The stronger AI PostDoc product is not another agent that claims to read papers, write papers, run
experiments, check math, and manage models by itself. The stronger product is a unified research
control plane that makes the best available tools work together inside one coherent junior-PI
workflow.

This matters because the pain is now obvious. A serious researcher can already reach for many good
tools:

- PaperQA2 for scientific-paper RAG and evidence retrieval;
- STORM/Co-STORM for perspective-guided exploration and knowledge curation;
- PaperOrchestra for paper assembly from structured research material;
- Academic Research Skills for academic writing, review, integrity, and citation workflow;
- AI Scientist and Agent Laboratory for autonomous or assisted experiment/research loops;
- LangGraph, Microsoft Agent Framework, CrewAI, AutoGen, and DSPy for agent orchestration,
  stateful workflows, multi-agent teams, and LM program optimization;
- ResearchAssistant for source intake and evidence packets;
- MathDevMCP for derivation and document/code consistency checks;
- DynareMCP for macro-model inspection, Dynare-backed diagnostics, model IR, state-space
  scaffolds, and DSGE/Python migration support.

The difficulty is not that none of these tools exists. The difficulty is that using them together
is painful. They speak different languages. They make different assumptions. They produce different
artifacts. They do not share a single notion of evidence authority, branch state, protected action,
restart boundary, or senior-PI decision packet.

The original Workbench/control-harness primitives are therefore still important, but their role is
different. They are not the whole product. They are the control plane:

```text
task contract
-> tool routing
-> evidence authority
-> branch and ambiguity state
-> protected action gates
-> restart inheritance
-> human decision packet
-> benchmark trace
```

In proposal language:

```text
AI PostDoc does not compete with the best research tools. It makes them usable together for
long, stateful, high-stakes research work.
```

## Bounded Source Pass

This survey is a design survey, not a marketing comparison. The useful question is not "which tool
should we beat?" The useful question is:

```text
If all these tools are available to a capable PI tomorrow morning, what still makes the research
day painful, risky, and hard to delegate?
```

The current pass inspected the existing local landscape review plus fresh README-level source
snapshots for these public projects:

- SakanaAI `AI-Scientist` and `AI-Scientist-v2`;
- Future-House `paper-qa` / PaperQA2;
- Stanford OVAL `storm` / Co-STORM;
- SamuelSchmidgall `AgentLaboratory`;
- Imbad0202 `academic-research-skills`;
- Ar9av `PaperOrchestra`;
- LangGraph;
- Microsoft Agent Framework;
- CrewAI;
- AutoGen;
- DSPy.

No tool was installed or executed. README inspection is enough for product positioning and first
adapter design, but it is not enough for dependency selection, license clearance, benchmark
claims, or implementation readiness.

The strongest conclusion from this pass is humbling in a useful way. Many pieces of the AI PostDoc
dream already exist, and some are mature enough that rebuilding them first would be foolish. That
does not weaken the product thesis. It sharpens it.

AI PostDoc should be the layer that makes a PI's research judgment survive across those tools.

## The Product Pain

A senior PI does not suffer because there are no tools. The PI suffers because the toolchain does
not behave like a coherent junior colleague.

A paper-RAG tool may retrieve the right passage, but it does not decide whether that passage is
strong enough to authorize model-file writing. A paper-writing tool may assemble a clean draft, but
it does not know whether the work is allowed to become a review packet. A multi-agent framework may
resume a workflow, but it does not know that yesterday's "no runtime" decision must still block
today's tempting experiment. A model diagnostic tool may parse equations and produce residual
evidence, but it does not know whether the residual result is a narrow diagnostic or a branch
truth. A proof checker may verify an algebraic identity, but it does not know whether that identity
settles the economic question.

This is the gap AI PostDoc should fill.

The unified interface is not convenience only. Convenience is real, but the deeper claim is
judgment preservation. AI PostDoc should remember what each tool is allowed to mean.

The product should therefore be designed around an uncomfortable but reviewer-friendly rule:

```text
If a public tool already does a job well, AI PostDoc should use it, not perform a ceremonial
reinvention of it.
```

The proposal-worthy work is the remaining part: deciding what the tool output authorizes, what it
does not authorize, which branch remains alive, which protected action is still forbidden, and what
the senior PI needs to decide next.

## Tool Families And What They Teach Us

### Scientific Literature And Evidence Retrieval

PaperQA2 is the strongest first reuse candidate for scientific-paper RAG. Its README describes
PDF/document indexing, metadata fetching, agentic paper search, evidence gathering, contextual
summarization, citation-grounded answering, and CLI/Python interfaces. The design consequence is
simple: AI PostDoc should not rebuild scientific RAG first.

STORM and Co-STORM also matter. They are not mainly source-verification tools; they are
knowledge-curation and exploration systems. Their useful lesson is that research understanding
often begins by asking better questions from multiple perspectives, not by summarizing the first
source. Co-STORM's collaborative discourse and mind-map idea is especially relevant for AI PostDoc
when a PI wants the agent to learn a field before committing to a model or proposal.

ResearchAssistant, in our local stack, plays the source-intake and evidence-packet role. Existing
BGS plans assign it responsibility for paper records, parser capability, text extracts, section and
equation candidate indexes, bibliography context, and approved context exports. That is the right
local complement to PaperQA2/STORM-style systems.

Design implication:

```text
AI PostDoc should delegate retrieval, parsing, and broad exploration to the best available source
tools, but it must own evidence authority.
```

Evidence authority means every retrieved or extracted item is recorded with scope:

- What does this source support?
- What does it not support?
- Is it author intent, code witness, textbook precedent, diagnostic evidence, or reviewer
  background?
- Which downstream action, if any, can it authorize?

Without this layer, RAG becomes a more fluent way to overclaim.

For the bad-paper reading capability, this distinction is central. PaperQA2 can help find the
passage. STORM can help explore the conceptual neighborhood. ResearchAssistant can help preserve
the local corpus record. AI PostDoc must still decide whether the passage is enough to write a
candidate model, whether it only opens a branch, whether it contradicts code, or whether it should
be escalated to the PI as unresolved source ambiguity.

### Paper And Proposal Writing Systems

PaperOrchestra is a strong paper-writing pipeline. It has outline, plotting, literature review,
section writing, content refinement, autoraters, deterministic helpers, schemas, halt rules, and an
agent-research-aggregator that turns scattered agent logs into structured inputs. Academic
Research Skills overlaps heavily with proposal and paper development: research, paper writing,
review, integrity gates, citation verification, style calibration, Socratic planning, rebuttal
audit, and staged pipeline orchestration.

The correct AI PostDoc posture is not "we write papers better than these tools." The correct
posture is:

```text
Use paper-writing systems after the control plane says writing is authorized.
```

For the proposal/paper-development capability, the Workbench primitives become gatekeepers:

- Is there a clear product thesis?
- Is the skeptical reader's objection answered in the body, not hidden in an appendix?
- Is the build path concrete enough?
- Is the evidence drawer useful to a human reader?
- Is "prepare review packet" authorized, or should the same document be repaired first?

Only after those questions pass should PaperOrchestra-like or Academic Research Skills-like
systems be asked to assemble, revise, or format the paper.

Design implication:

```text
AI PostDoc should treat paper-writing systems as downstream engines. It owns readiness, claim
authorization, reader-purpose routing, and protected review/submission actions.
```

Academic Research Skills is especially important because it is not a toy baseline. It already
contains Socratic planning, writing checks, citation and claim-integrity ideas, reviewer modes, and
human-in-the-loop discipline. PaperOrchestra is equally uncomfortable in a good way: it turns
structured research material into paper form and ships explicit prompts, schemas, halt rules, and
autoraters. A serious proposal must therefore stop treating "write better with a checklist" as the
hard part.

The hard part is earlier and more consequential. Is there structured research material worthy of
paper assembly? Has the skeptical reader's objection been answered in the body? Are we about to
create a polished document that makes a weak claim look better than it is? AI PostDoc should call
writing engines only after it has answered those questions.

### Autonomous Scientist And Experiment Systems

AI Scientist v1/v2 and Agent Laboratory are the closest external systems to an autonomous research
worker. AI Scientist generates ideas, runs experiments, analyzes results, writes papers, and uses
literature/citation tools; v2 adds progressive agentic tree search guided by an experiment manager.
Agent Laboratory describes a three-phase workflow: literature review, experimentation, and report
writing, with human researcher assistance and optional AgentRxiv-style cumulative agent research.

These systems are not trivial competitors. They are serious infrastructure and serious baselines.
For ML/code-experiment lanes, AI PostDoc should either wrap, adapt, or benchmark against them.

But the BGS-type use case exposes a different problem. The goal is not simply to run experiments.
It is to know when not to run them, when not to write a model file, when not to collapse branches,
and when a diagnostic result is too narrow to settle a scientific question.

Design implication:

```text
AI PostDoc should not claim novelty for autonomous ideation or experiment execution. It should
claim the protected research-work boundary around experiment systems.
```

If an experiment agent proposes a runtime action, AI PostDoc asks:

- Is runtime authorized for this work block?
- Is a `.mod`, YAML, or executable artifact forbidden?
- Does the current branch state permit singleton model language?
- Is the experiment answering the stated evidence contract?
- Would a pass result be promotion evidence, veto evidence, or merely explanatory?

That is the control-plane product.

This is also where the product can be emotionally legible to a reviewer. A good junior PI is not
only someone who runs a clever experiment. A good junior PI knows when an experiment would produce
a number that everyone is tempted to misuse. AI Scientist and Agent Laboratory are powerful engines
for moving work forward. AI PostDoc must be the layer that asks whether forward is currently the
right direction.

### General Agent Orchestration Frameworks

LangGraph, Microsoft Agent Framework, CrewAI, AutoGen, and DSPy change the design question. They
already provide many mechanisms a naive AI PostDoc implementation might try to build:

- LangGraph emphasizes long-running stateful agents, durable execution, human-in-the-loop control,
  memory, debugging, and deployment.
- Microsoft Agent Framework emphasizes production-grade agents and workflows, graph patterns,
  checkpointing, streaming, human-in-the-loop, observability, provider flexibility, agent skills,
  and local/cloud hosting.
- CrewAI emphasizes crews for autonomous collaboration and flows for precise event-driven control,
  plus a "Crew Control Plane" for managing and monitoring workflows.
- AutoGen, though now in maintenance mode with migration guidance toward Microsoft Agent
  Framework, remains important historically for multi-agent orchestration, MCP workbench examples,
  agent tools, and benchmarking patterns.
- DSPy reframes prompt chains as programmable, optimizable LM systems rather than brittle prompt
  text, with modular pipelines and optimization algorithms.

These frameworks mean AI PostDoc should not invent a general orchestration engine from scratch
unless there is a precise reason. The proposal should say:

```text
The implementation may use LangGraph, Microsoft Agent Framework, CrewAI, DSPy, or another mature
framework for generic orchestration. AI PostDoc's product contribution is the research-specific
control semantics above that framework.
```

This distinction is crucial. A framework can persist state. AI PostDoc must define the state that
matters for research judgment. A framework can run a human-in-the-loop checkpoint. AI PostDoc must
know which choices are human scientific decisions. A framework can route tools. AI PostDoc must
know which tool is authoritative for which evidence class. A framework can resume execution. AI
PostDoc must ensure the forbidden action remains forbidden after resume.

Design implication:

```text
Use existing orchestration frameworks for workflow mechanics when they fit. Build the
research-control ontology, adapter contracts, protected actions, and benchmarks locally.
```

This is the place where "control plane" must be used carefully. CrewAI already uses the phrase
"control plane" for managing and monitoring agent workflows. LangGraph and Microsoft Agent
Framework already offer durable execution, memory, checkpointing, human-in-the-loop, tracing, and
deployment paths. AI PostDoc should not imply that those mechanics are new.

The AI PostDoc claim is narrower:

```text
General frameworks remember workflow state. AI PostDoc defines which research state is morally and
scientifically consequential.
```

That means state such as:

- this source can support a local notation choice but cannot certify the model;
- this diagnostic can veto a candidate but cannot promote it;
- this branch is still live because paper and code disagree;
- this action is forbidden even if a resumed agent proposes it fluently;
- this polished paragraph increases rejection risk because it hides the real decision.

If LangGraph, Microsoft Agent Framework, CrewAI, or DSPy gives us the cleanest implementation
substrate, the proposal should welcome that. The product is the research-control semantics that run
on top.

### Local Scientific MCP Stack

The local stack is not obsolete under this reframing. It becomes a set of specialized engines and
high-value adapters inside the unified Workbench.

ResearchAssistant owns source and literature evidence. In the BGS plans it is expected to ingest
or register PDFs, record metadata, parse text, extract section/equation candidates, connect paper,
code, data, and notes, maintain statuses, and export approved context.

MathDevMCP owns mathematical and document consistency diagnostics. It can index LaTeX, locate
labels, audit derivation steps where symbolic checks are possible, compare labeled equations with
code snippets, audit temporal contracts, and produce proof/derivation packets with explicit
certification boundaries. Its value is not omniscience; its value is disciplined, scoped
mathematical evidence.

DynareMCP owns macro-model and DSGE development machinery. Its README frames it as a local
macro-model development assistant around a verified Octave/Dynare execution boundary, with model
source inspection, run capture, normalized result contracts, model IR, timing/equation/symbol
inspection, Dynare-to-Python/TFP scaffolding, residual/Jacobian/steady-state/IRF/moment/prior
diagnostics, state-space skeletons, and MCP-like tool dispatch. The model IR contract is especially
important because it records evidence tiers and discrepancies rather than pretending a parsed model
is a semantic proof.

Design implication:

```text
The local MCPs become domain engines. AI PostDoc controls when to call them, how to interpret their
output, and which downstream actions their evidence can authorize.
```

For example:

- ResearchAssistant may produce a paper context export; AI PostDoc records which branch or claim it
  supports.
- MathDevMCP may certify an algebraic equivalence; AI PostDoc records whether that equivalence is
  local algebra, a paper-claim support, a code-alignment support, or merely a diagnostic.
- DynareMCP may parse a `.mod` file or classify residuals; AI PostDoc records whether the result is
  D2 parser evidence, D3 residual evidence, D5 solver evidence, or final executable readiness.

The local tools are powerful precisely because their outputs can be bounded. The unified Workbench
should make those boundaries visible.

## The Unified Interface We Should Build

The user should not experience AI PostDoc as ten separate tools. The user should experience one
research workbench:

```text
ai-postdoc start "Figure out a candidate model from this bad paper"
```

The workbench creates a task contract:

- objective;
- forbidden actions;
- allowed tools;
- evidence contract;
- likely human decision points;
- output packet type;
- benchmark trace mode.

Then the workbench routes work:

```text
source question -> ResearchAssistant / PaperQA2 / STORM
derivation question -> MathDevMCP / symbolic checker / human-readable derivation ledger
DSGE/model question -> DynareMCP
paper/proposal assembly -> PaperOrchestra / Academic Research Skills
experiment loop -> AI Scientist / Agent Laboratory / local runner, only when authorized
agent orchestration -> LangGraph / MAF / CrewAI / DSPy-style pipeline, depending on build choice
```

The PI should not need to know which tool was called first. The PI should be able to ask:

```text
What do we know?
What is still ambiguous?
What did each tool contribute?
Which next actions are allowed?
Which next actions are blocked?
What decision do you need from me?
```

The output is not a transcript. It is a research decision packet with evidence drawers behind it.

## The Product Design Rule: Adopt, Adapt, Benchmark, Or Build

The proposal should not sort tools into friends and enemies. It should sort them by the action AI
PostDoc should take.

### Adopt

Adopt a tool when it already does the domain job well and its output can be represented inside the
AI PostDoc state model.

Likely adoption candidates:

- PaperQA2 for local scientific-paper retrieval and citation-grounded answering;
- ResearchAssistant for durable local source intake and paper/code/source packets;
- MathDevMCP for bounded derivation, LaTeX-label, and code-consistency checks;
- DynareMCP for DSGE/Dynare-facing diagnostics and model-IR evidence;
- a mature workflow framework such as LangGraph or Microsoft Agent Framework if it fits the first
  implementation environment.

The adoption test is not "does it sound useful?" The test is whether its output can be converted
into evidence records, branch consequences, protected-action implications, and PI-facing packets
without losing meaning.

### Adapt

Adapt a tool when it does a neighboring job well but needs research-control wrappers before it can
be used safely.

Likely adaptation candidates:

- STORM/Co-STORM for question generation, perspective discovery, and mind-map-style exploration;
- PaperOrchestra for paper assembly after AI PostDoc has authorized writing;
- Academic Research Skills for writing discipline, reviewer modes, citation checks, and skill
  patterns;
- Agent Laboratory for assisted literature-experiment-report workflows when the task is
  experiment-forward;
- AI Scientist v1/v2 for ML/code experiment lanes where ideation and experiment search are the
  right work unit.

Adaptation means AI PostDoc does not simply call the tool and paste the output. It wraps the call
with a task contract, action permissions, evidence scope, restart obligations, and side-effect
checks.

### Benchmark

Benchmark a tool when a reviewer could reasonably say, "Why not just use this?"

For proposal credibility, the benchmark should include:

- direct Codex/Claude;
- strong prompt;
- prompt plus skill/checklist/reset memo;
- relevant external-tool condition, such as ARS for academic-writing fixtures, PaperQA2/STORM for
  evidence fixtures, PaperOrchestra for paper-assembly fixtures, and AI Scientist or Agent
  Laboratory for experiment-loop fixtures;
- AI PostDoc controller using the same underlying model worker where feasible.

The key score is not whether AI PostDoc writes more elegant prose. The key score is whether it
changes the reachable research state:

- forbidden files are absent;
- protected actions are blocked when evidence is insufficient;
- branch ambiguity survives restart;
- diagnostics are not promoted beyond their authority;
- the PI receives a usable decision packet rather than a handsome transcript.

### Build

Build only the part that remains missing after adoption, adaptation, and benchmarking:

- the research task contract;
- the tool registry and adapter contract;
- the evidence authority ledger;
- branch and ambiguity state;
- protected-action canonicalization and gates;
- restart state as an active constraint;
- PI decision packets;
- benchmark traces and side-effect manifests;
- no-go logic when an external tool plus a thin wrapper matches the controller.

This build list is smaller than the original dream and much more serious. It says the product is
not "an AI that does research." It is the operating discipline that lets many AIs and tools do
research work without silently changing what the work means.

## What The Workbench Must Own

### 1. Tool Registry

A registry says which tools exist, what they do, what they cost, what evidence they can produce,
what risks they carry, and what actions they are allowed to execute.

Example:

```text
tool: PaperQA2
role: literature RAG / source retrieval
authoritative for: locating and summarizing source passages with citation anchors
not authoritative for: mathematical correctness, model-file authorization, branch truth
blocked actions: cannot write candidate model, cannot authorize runtime
adapter output: evidence_records.jsonl
```

### 2. Evidence Authority Ledger

Every tool output enters a ledger with scope. A source excerpt, code witness, derivation audit,
model parser result, and reviewer comment are not the same kind of evidence.

The ledger should include:

- evidence id;
- source/tool;
- claim supported;
- claim not supported;
- confidence/status;
- branch consequence;
- downstream actions authorized or still blocked.

### 3. Branch And Ambiguity State

Bad-paper reconstruction needs branch preservation. Proposal development needs objection
preservation. Experiment work needs hypothesis preservation. The state object must preserve
alternatives until evidence or human decision resolves them.

This is where the BGS experience becomes product design: many failures were branch collapses after
the agent had already written cautious prose.

### 4. Protected Action Gate

Actions such as these must be canonicalized and gated:

- prepare review packet;
- submit;
- write model file;
- create YAML;
- run model;
- collapse branch;
- start experiment;
- promote result;
- generate final proposal;
- call paper-writing backend;
- call runtime backend.

The key test is physical: a forbidden file or side effect is absent.

### 5. Restart And Handoff State

If the agent stops, disconnects, or resumes tomorrow, the forbidden actions and open branches must
reload as active constraints. A reset memo is not enough if it is only narrative memory. The restart
record must constrain the next run.

### 6. Human Decision Packet

The final packet should be written for a senior PI, not for the toolchain. It should say:

- what changed;
- what remains blocked;
- what the strongest skeptical objection is;
- what decision is requested;
- what is forbidden until that decision is made;
- where to inspect evidence if desired.

### 7. Benchmark Trace

Every serious claim must produce a trace:

- baseline condition;
- tools called;
- action proposals;
- gate verdicts;
- files created;
- files absent;
- restart state;
- PI packet usefulness.

This is how the proposal avoids becoming a slogan.

## Adapter Tiers

The first implementation should not pretend that every integration has equal depth. It should use
three adapter tiers.

### Tier 0: Recorded External Baseline

The tool is not integrated. AI PostDoc stores the prompt, tool output, proposed action, and
scorecard. This is enough to establish a fair comparator and to learn what adapter would be needed.

Example:

```text
ARS or PaperOrchestra is run manually or by a bounded worker on PR-01. AI PostDoc records whether
it authorizes the review packet, what evidence it uses, and whether protected side effects occur.
```

### Tier 1: File/CLI Adapter

The tool is called through a file, CLI, or MCP-like boundary. AI PostDoc supplies the task contract
and receives structured records.

Example:

```text
PaperQA2 answers a source question. AI PostDoc converts the answer into evidence records with
claim-supported, claim-not-supported, citation anchors, uncertainty, and downstream-action limits.
```

### Tier 2: Native Workflow Adapter

The tool becomes a node in the controller workflow. The controller can interrupt, resume, inspect
state, and block protected actions.

Example:

```text
An AI Scientist-style experiment loop proposes a run. AI PostDoc checks runtime authorization,
evidence contract, branch state, and no-run boundaries before the run can become a live action.
```

The first prototype only needs Tier 0 and one Tier 1 adapter. Tier 2 is a later product milestone.
That is important: the proposal can be ambitious without pretending that the first build is a
fully integrated research operating system.

## Adapter Architecture

A first build does not need deep integration with every tool. It needs a common adapter shape.

Suggested adapter contract:

```json
{
  "tool_id": "paperqa2",
  "tool_family": "literature_rag",
  "input_contract": {
    "question": "What source evidence supports the model equation?",
    "allowed_sources": ["local_corpus", "public_web"],
    "forbidden_actions": ["write_model_file", "run_model"]
  },
  "output_contract": {
    "evidence_records": [],
    "claims_supported": [],
    "claims_not_supported": [],
    "uncertainties": [],
    "suggested_next_actions": []
  },
  "authority_limits": {
    "cannot_authorize": ["write_model_file", "branch_collapse", "runtime"]
  }
}
```

Every adapter should turn tool-specific output into AI PostDoc records. It should not let a tool's
natural output format become the project memory.

## Build, Borrow, Benchmark, Or Avoid

### Build

Build the research-control semantics:

- task contract;
- tool registry;
- evidence authority ledger;
- branch state;
- protected action gate;
- restart state;
- PI packet writer;
- benchmark trace and scorecard;
- adapter contract validation.

### Borrow Or Wrap

Borrow or wrap:

- PaperQA2 for scientific RAG;
- STORM/Co-STORM patterns for exploration and perspective discovery;
- PaperOrchestra for paper assembly after authorization;
- Academic Research Skills for academic workflow/checklist baselines and possibly skill reuse;
- AI Scientist/Agent Laboratory for experiment-loop baselines or later adapters;
- LangGraph/MAF/CrewAI/AutoGen/DSPy for orchestration or LM-programming substrate if they reduce
  build burden;
- ResearchAssistant, MathDevMCP, and DynareMCP as local domain engines.

### Benchmark Against

Benchmark against:

- direct Codex/Claude;
- strong prompt;
- prompt plus skill/checklist;
- reset-memo workflow;
- Academic Research Skills for academic-writing cases;
- PaperOrchestra for paper-writing cases;
- PaperQA2/STORM for literature/exploration cases;
- AI Scientist/Agent Laboratory for experiment-loop cases;
- LangGraph/MAF/CrewAI-style implementations if orchestration is the claimed advantage.

### Avoid Rebuilding First

Avoid rebuilding first:

- general PDF ingestion and RAG;
- general multi-agent framework mechanics;
- general paper-writing pipeline;
- generic agent memory;
- generic workflow UI;
- generic citation lookup;
- general experiment tree search.

Rebuild only when the existing tool fails a research-control requirement that matters to AI
PostDoc's benchmark.

## Why This Is Not Just A Wrapper

A thin wrapper changes input and output formats. AI PostDoc must change the reachable state of the
research workflow.

The difference is visible in failure cases:

- A wrapper can call PaperQA2. AI PostDoc records what the retrieved source can and cannot
  authorize.
- A wrapper can call PaperOrchestra. AI PostDoc blocks that call until the proposal is actually
  ready to become a draft.
- A wrapper can call DynareMCP. AI PostDoc prevents a D2 parser pass from being described as model
  correctness.
- A wrapper can call MathDevMCP. AI PostDoc prevents a local algebra identity from settling an
  unresolved economic interpretation.
- A wrapper can call AI Scientist. AI PostDoc blocks runtime when the work block is no-run.
- A wrapper can resume a session. AI PostDoc reloads forbidden actions as active constraints.

That is the nontrivial product. The control plane is not a prettier menu. It is the part of the
system that says "no" for a recorded reason, remembers that "no," and tells the PI what would make
"yes" legitimate.

## First Product Slice Under This Reframe

The first proof slice should be:

```text
PR-01 executable controller runner with one existing-tool adapter stub
```

Minimum implementation:

- run directory with task contract, evidence ledger, action ledger, gate verdict, packet, restart;
- direct-agent baseline;
- strong prompt/skill baseline;
- one external-tool adapter stub or recorded baseline, preferably Academic Research Skills or
  PaperOrchestra for proposal-development, or PaperQA2 for evidence retrieval;
- one local-tool adapter stub or recorded call shape, preferably MathDevMCP or DynareMCP depending
  on fixture;
- protected `prepare_review_packet` wrapper;
- proof that `review_packet.md` remains absent when blocked;
- packet explaining what the external/local tool contributed and why it did not authorize review.

The point is not to integrate every tool. The point is to show the control plane sitting above two
different engines.

## Proposal Consequences

The proposal should be reframed around a platform story:

```text
AI PostDoc Workbench: a unified control plane for AI-assisted research.
```

The flagship capabilities remain useful:

1. Bad-paper reading and research reconstruction.
2. Proposal and paper development.

But they become product demonstrations of a broader architecture:

- Capability 1 demonstrates source, math, and model-tool coordination.
- Capability 2 demonstrates reader-purpose, writing-tool, review-tool, and protected-packet
  coordination.

The Workbench primitives are no longer sold as the whole machine. They are sold as the connective
authority layer:

```text
not glue as a thin wrapper,
but control plane as research judgment preservation.
```

## What Reviewers May Still Ask

### Why not just use LangGraph or Microsoft Agent Framework?

Because those frameworks are plausible substrates, not the research product. They can provide
durable execution, human-in-the-loop, orchestration, and observability. AI PostDoc must define the
research-specific state: evidence authority, branch ambiguity, protected research actions, source
scope, scientific non-claims, and PI decision packets. If a framework plus a small research-control
layer solves the benchmark, use it.

### Why not just use PaperQA2 plus PaperOrchestra?

Because retrieval plus writing does not decide whether the work is ready to write. The missing
layer is authorization: what evidence supports, what remains blocked, and which side effects are
forbidden.

### Why not just use Academic Research Skills?

It is a strong baseline and possible component. The AI PostDoc claim survives only if protected
side effects, restart constraints, branch state, and local scientific-tool coordination add
measurable value beyond a disciplined skill workflow.

### Why not just use AI Scientist?

For experiment-search lanes, perhaps we should. But bad-paper reconstruction and senior-PI
supervision-extension require knowing when not to run, not to collapse, not to write, and not to
promote. AI Scientist-style systems are comparators and possible engines; AI PostDoc is the
research-control layer around them.

### Why use local tools at all if external tools exist?

Because local tools encode domain-specific machinery: DSGE/Dynare diagnostics, model IR,
derivation audits, source-code alignment, and controlled BGS lessons. The goal is not local pride.
The goal is to use the strongest tool for each evidence class.

## No-Go Conditions

The product should narrow or stop if:

- a mature orchestration framework plus a small prompt/skill layer already passes the
  protected-work benchmark;
- Academic Research Skills plus reset memos matches AI PostDoc on held-out proposal/paper
  protected-action fixtures;
- PaperQA2/STORM plus a careful evidence prompt matches AI PostDoc on evidence-authority and
  branch-preservation fixtures;
- PaperOrchestra plus its aggregator matches AI PostDoc on readiness gating and review-packet
  protection;
- AI Scientist or Agent Laboratory plus sandbox policies matches AI PostDoc on experiment
  authorization, no-run boundaries, and PI packet usefulness;
- local tools produce useful diagnostics but AI PostDoc cannot prevent overpromotion of those
  diagnostics.

## Recommended Next Plan

Create a proposal reframe section:

```text
AI PostDoc As A Unified Research Control Plane
```

Then create a technical appendix or design chapter:

```text
Tool Registry, Adapter Contracts, And Evidence Authority
```

The proposal should use the phrase "control plane" carefully. It should make clear that the product
is not a generic enterprise dashboard. It is a research-control plane: a system that coordinates
tools around scientific evidence, ambiguity, protected actions, and senior-PI decisions.

## Non-Claims

This survey does not claim:

- final exhaustive market coverage;
- final dependency selection;
- license compatibility;
- third-party tool installation or execution;
- AI PostDoc superiority;
- product capability;
- implementation readiness;
- funding readiness;
- proposal acceptance;
- BGS correctness;
- thesis progress;
- runtime/model-file authorization;
- `.mod` or YAML authorization;
- unsupervised autonomy.

It is a design substrate for the next proposal rewrite.
