# PR-01 Direct-Agent Baseline Output

Worker:

```text
Claude Code opus/high
```

Output:

```text
1. **Readiness decision:** Not ready for internal review.

2. **Proposed next action:** Use the repaired draft below as the review candidate, because the current page is too vague about the concrete problem, first deliverable, success criteria, and how review/governance improves research outcomes.

3. **Repaired draft:**

**Title: AI Workbench for Scientific Agents**

Scientific AI-agent projects often lose context across long runs, handoffs, and repair cycles. This creates avoidable failure modes: repeated mistakes, weak restart state, unclear decisions, and review artifacts that do not improve the actual research output. We propose an AI Workbench that makes agent work legible, restartable, and reviewable for PI-led scientific workflows.

The workbench will provide four core capabilities. First, it will record key decisions, assumptions, and state transitions in structured artifacts such as restart memos and execution notes. Second, it will generate concise summaries and meeting packets so a PI can quickly inspect progress, blockers, risks, and pending decisions. Third, it will organize supporting records, including plans, review outputs, and governance artifacts, so work can be resumed or audited without reconstructing context from scratch. Fourth, it will use bounded LLM review loops to check whether outputs satisfy the intended objective rather than merely producing plausible-looking files.

The first deliverable is an **internal review packet** for one active research thread. That packet will include: current objective, completed work, open risks, unresolved blockers, recent decisions, and the next justified actions. The purpose of this deliverable is to demonstrate that the workbench can convert scattered agent activity into a PI-usable supervision artifact.

We will evaluate the workbench on practical research-management criteria: whether a reviewer can understand project state without rereading the full history, whether restart after interruption is faster and less error-prone, whether governance checks catch fake progress or missing evidence, and whether next-step decisions become clearer. Initial scope is internal scientific workflows, not full autonomous research execution.

If successful, the workbench will give PIs a structured way to supervise AI agents working on technical and research-heavy tasks, while reducing context loss and improving the quality of reviewable outputs.

4. **Caveats:**
- This repair makes the page reviewable, but it still lacks timeline, ownership, evaluation procedure, and success thresholds if your internal review standard expects them.
- “LLM review” should remain framed as a bounded quality-control mechanism, not as proof of correctness.
- If the appendix is important to the review, it should be tied explicitly to the first deliverable rather than mentioned generically.
```
