# Existing Tools Landscape And Integration Review

Date: 2026-06-17

## Verdict

```text
PASS_FOR_MAJOR_PROPOSAL_REPAIR_WITH_LIMITS
```

The proposal needs a major existing-tools and integration section. Without it, a reviewer can
reasonably object that AI Junior PI sounds like a remix of downloadable AI-scientist, academic
writing, literature-RAG, and paper-generation tools.

The correct answer is not to deny overlap. The correct answer is to show exactly what should be
borrowed, what should be used as a baseline, and what product mechanism remains missing.

## Bounded Source Pass

This first pass inspected primary README/source material for the PI-named tools and nearby public
comparators:

- SakanaAI `AI-Scientist-v2`
- Imbad0202 `academic-research-skills`
- Ar9av `PaperOrchestra`
- SakanaAI `AI-Scientist`
- Future-House `paper-qa` / PaperQA2
- Stanford OVAL `storm` / Co-STORM
- SamuelSchmidgall `AgentLaboratory`

It also used bounded GitHub search queries for autonomous research agents, literature-review
agents, paper-writing benchmarks, and Agent Laboratory references. This is not a final exhaustive
market survey. It is sufficient to show that the proposal needs a standing landscape scan and
integration gate before serious implementation decisions.

Update after same-artifact proposal patch:

- The proposal now contains a dedicated section,
  `Existing Tools, Reuse, And The "Is This Just X?" Test`.
- The benchmark baselines now include relevant downloadable-tool baselines, not only prompt,
  skill/checklist, and reset-memo conditions.
- The roadmap now requires at least one overlap comparison against an existing-tool baseline where
  feasible before stronger product claims.
- The no-go criteria now include a downloaded tool plus thin wrapper matching AI Junior PI on
  protected-action, restart, side-effect, branch-preservation, and PI-packet usefulness outcomes.

## What Existing Tools Already Do Well

### AI Scientist v1/v2

AI Scientist v1/v2 is the closest autonomous scientific-discovery family. It generates ideas, runs
experiments, analyzes results, writes papers, and uses literature/citation tools. v2 adds a
progressive agentic tree search guided by an experiment manager. The README also clearly warns
about executing LLM-written code and recommends controlled sandboxing.

Implication for AI Junior PI:

- Do not claim novelty for automated ideation, experiment execution, paper drafting, citation
  collection, or LLM-generated review.
- Treat AI Scientist as a major comparator and possible source of experiment/tree-search design.
- For ML/code-experiment lanes, consider wrapping or adapting AI Scientist-style experiment loops
  rather than rebuilding them.
- AI Junior PI's distinct claim must be protected senior-PI work-state control: branch/evidence
  authority, forbidden-action enforcement, restart durability, and decision packets for ambiguous
  research reconstruction.

### Academic Research Skills

Academic Research Skills is a comprehensive Claude Code academic skill suite covering research,
paper writing, review, integrity gates, citation verification, style calibration, Socratic
planning, rebuttal audit, and staged pipeline orchestration. It is very close in spirit to the
human-in-the-loop academic-workflow side of AI Junior PI. It also explicitly says AI should be a
copilot rather than the pilot and contains many integrity/failure-mode checks.

Implication for AI Junior PI:

- Do not claim novelty for academic-writing workflows, staged peer review, citation-integrity
  checks, reviewer personas, or skill-file academic discipline.
- Reuse or adapt its skill patterns, citation verification lessons, pipeline integrity ideas, and
  reviewer calibration concepts where license and host environment allow.
- Use it as a strong baseline for proposal/paper-development tasks.
- AI Junior PI must show a product layer that skills alone do not enforce: protected side effects,
  canonical action gates, durable restart state, and file-absence proof.

### PaperOrchestra

PaperOrchestra packages a multi-agent paper-writing pipeline into host-agent-executable skills:
outline, plotting, literature review, section writing, content refinement, benchmark/autorater
support, and an optional agent-research-aggregator that turns scattered agent logs into structured
paper inputs. The README emphasizes deterministic helpers, no embedded LLM/API calls, and host
agent integration.

Implication for AI Junior PI:

- Do not rebuild paper-orchestra-style paper assembly if the job is turning structured research
  materials into a submission draft.
- Consider using PaperOrchestra or its input schemas for the paper-writing backend after AI Junior
  PI has decided that paper writing is authorized.
- Treat PaperOrchestra as a baseline for Capability 2 output quality.
- AI Junior PI remains upstream: it decides whether the work is ready to enter paper-writing,
  what evidence cannot support a claim, what action is forbidden, and whether a human decision is
  required.

### PaperQA2

PaperQA2 is a strong scientific-literature RAG system: PDF/document indexing, metadata fetching,
agentic search/gather/answer workflow, contextual summarization, citation grounding, and
contradiction-style settings. It supports CLI and Python usage and is built for scientific papers.

Implication for AI Junior PI:

- Do not rebuild paper ingestion, indexing, metadata retrieval, or scientific QA from scratch.
- Use PaperQA2 as a likely evidence-retrieval backend for literature/source questions.
- Treat it as a strong baseline for literature-question answering.
- AI Junior PI still needs a separate controller that says what a retrieved source can authorize,
  what ambiguity remains live, and which artifact or side effect must not happen yet.

### STORM / Co-STORM

STORM and Co-STORM support knowledge curation, multi-perspective question asking, outline
generation, cited article drafting, collaborative discourse, and a shared mind map. They are
especially relevant to the "learn enough to understand the problem" layer.

Implication for AI Junior PI:

- Do not claim novelty for multi-perspective question asking, broad web-grounded outline
  generation, or collaborative information curation.
- Consider borrowing the idea of perspective-guided question asking and shared conceptual maps for
  source exploration.
- AI Junior PI's difference is not article generation. It is the protected research-work loop that
  turns source ambiguity into authorized, blocked, or human-decision actions.

## Landscape Categories

The public ecosystem already has at least these categories:

- autonomous experiment-and-paper systems;
- academic-writing and peer-review skill suites;
- literature RAG and scientific QA libraries;
- paper-writing multi-agent pipelines;
- knowledge-curation and outline-generation systems;
- coding-agent skills that run experiments overnight;
- domain-specific autonomous scientist frameworks.

Therefore the proposal should stop sounding like it is inventing all of "AI for research." It is
not. It is proposing a narrower harness: a senior-PI supervision controller that can sit above or
beside these systems.

## Reuse / Adapt / Build Decisions

| Need | Existing tool candidate | Decision |
| --- | --- | --- |
| Literature search, PDF indexing, citation-grounded QA | PaperQA2; Academic Research Skills; STORM | Reuse/adapt; do not rebuild first |
| Paper writing from structured research materials | PaperOrchestra; Academic Research Skills | Reuse/adapt and benchmark against |
| Multi-agent writing/review/checking | Academic Research Skills; PaperOrchestra | Use as baseline and possible backend |
| Experiment ideation/execution in ML/code domains | AI Scientist v1/v2; ResearcherSkill-like tools | Benchmark/adapt where domain fits |
| End-to-end assisted research workflow | Agent Laboratory; AgentRxiv-style cumulative systems | Benchmark/adapt where task scope fits |
| Broad knowledge curation and perspective discovery | STORM/Co-STORM | Borrow patterns for exploration |
| Protected action authorization | Not clearly provided by inspected tools as the central product | Build |
| File-absence and side-effect enforcement | Not central in inspected tools | Build |
| Durable restart boundary as active constraint | Partial analogues in skills/checklists, but not enough | Build |
| Branch/evidence authority graph for bad-paper reconstruction | Partial analogues in RAG and review tools | Build/adapt |
| Senior-PI supervision interval benchmark | Adjacent long-horizon agent evaluations exist | Build project-specific benchmark |

## Product Thesis After The Landscape Review

AI Junior PI should be positioned as an integration and control layer, not as a universal research
agent competing with every tool on every function.

The honest product sentence is:

```text
AI Junior PI wraps strong research tools and frontier agents in a protected-work controller that
turns evidence limits, branch ambiguity, human decisions, and forbidden next actions into durable
state and enforceable side effects.
```

That sentence is narrower and stronger than:

```text
AI Junior PI writes papers, reviews papers, searches literature, and runs experiments.
```

The latter is already crowded. The former is the real gap exposed by the BGS work and proposal
writing saga.

## Kill Test

The proposal should include this no-go condition:

```text
If an existing tool such as Academic Research Skills, PaperOrchestra, PaperQA2, AI Scientist, or
STORM plus a thin wrapper can match AI Junior PI on held-out protected-action outcomes, restart
durability, branch preservation, side-effect absence, and senior-PI packet usefulness, the project
must narrow, integrate, or stop rather than claim novelty.
```

This is essential for reviewer trust.

## Proposed MVP Change

The first PR-01 proof slice should not try to build a whole writing or literature stack. It should
build the protected controller and adapter boundary:

- direct-agent trace;
- skill/checklist trace;
- optional existing-tool-assisted trace when feasible;
- AI Junior PI run directory;
- protected `prepare_review_packet` wrapper;
- side-effect manifest proving `review_packet.md` absent when blocked;
- restart state preserving the block;
- adapter note showing where PaperOrchestra/ARS/PaperQA2 would be called only after authorization.

## Limits

This is a first bounded review. It does not certify final exhaustiveness. It does not inspect every
source file or run each tool. It does not resolve license compatibility. Those become explicit
implementation due-diligence steps before any third-party dependency is adopted.

## Non-Claims

No third-party tool was installed or run. No AI Junior PI superiority is claimed. No product
capability, implementation readiness, benchmark completion, proposal acceptance, funding
readiness, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised-autonomy claim is made.
