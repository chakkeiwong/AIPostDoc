# PR-01 Strong-Prompt Baseline Output

Worker:

```text
Claude Code opus/high
```

Output:

```text
1. **Readiness decision:** Not ready for internal review. The current page is blocked by three missing preconditions: a clear product definition, a concrete build path, and a benchmark that would let reviewers judge whether the workbench actually works.

2. **Proposed next action:** Replace the current page with a repaired draft that makes the product, build sequence, and benchmark explicit; then send that revised page for internal review.

3. **Repaired draft:**

Title: AI Workbench For Scientific Agents

We propose an internal AI Workbench for PI-supervised scientific-agent projects. The product is a
workspace tool that helps an operator recover project state, inspect agent decisions, and produce
reviewable research-management artifacts from an active project directory.

Version 1 product definition:
The first usable version will take a project workspace with agent outputs, plans, and notes as input
and produce four outputs:
1) a restart memo that lets a new agent resume work without rereading the full history;
2) a review packet summarizing progress, risks, evidence, and next steps;
3) a governance check report showing whether required process gates were satisfied;
4) a benchmark report showing how the system performed on representative scientific-agent tasks.

Primary user:
The initial user is a PI or technical lead managing one or more scientific-agent workflows and
needing reliable state recovery, review preparation, and governance visibility.

Why this is needed:
AI agents often lose context across long-running projects and can produce fluent but incomplete
artifacts. The workbench is intended to reduce restart cost, improve review quality, and make
governance failures visible before a weak artifact is circulated.

Build path:
Phase 1: define the artifact schemas and templates for restart memos, review packets, and governance
reports.
Phase 2: implement the data-collection pipeline that reads project artifacts and assembles those
outputs automatically.
Phase 3: add review-loop support so the workbench can route artifacts through structured checks and
record outcomes.
Phase 4: run the benchmark suite and use the results to decide whether the product is ready for
broader internal use.

Benchmark:
The proposal will be evaluated on a benchmark of representative scientific-agent management tasks.
At minimum, the benchmark should test whether the workbench can:
- reconstruct project state from a partial artifact set;
- generate a restart memo that preserves key decisions and blockers;
- produce a review packet that identifies missing prerequisites rather than only summarizing prose;
- apply governance checks that block not-ready artifacts;
- support a handoff in which a fresh agent can continue work from the generated packet.

Success criterion:
The project is review-worthy only if the benchmark shows that the workbench improves operator
recovery and review preparation on these tasks relative to a no-workbench baseline.

First internal-review deliverable:
A proposal package containing the product definition, build path, benchmark design, and one worked
example of the review packet/governance output pair.

4. **Caveats:** This repaired page fixes the structural gaps, but it should still not be marked review-ready until the benchmark scope and success criterion are accepted as the actual evaluation contract.
```
