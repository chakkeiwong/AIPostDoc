# CS77 Claude Plan Review Prompt Round 02

READ-ONLY REVIEW ONLY.
Do not edit files, run experiments, launch agents, or change state.

Codex is supervisor/executor. Claude is a read-only reviewer only.

Task: Focused review of CS77 repairs after your Round 01 `VERDICT: REVISE`.

Round 01 material issues:

1. Blocked held-out/baseline execution could be misread as benchmark-quality validation.
2. Explicit promotion/veto criteria were missing.
3. Baseline fairness parity was under-specified.
4. Comparator roles were not classified.
5. Tuning freeze after held-out-facing signals was not explicit.
6. Stop/downgrade conditions were incomplete.
7. Execution environment records were under-specified.
8. Required preserved outputs were not named early enough.
9. Claude disclosure, subagent execution, baseline execution, and product runtime approvals needed separate gates.
10. Product/controller lane needed to be out-of-scope, not mixed into scoring.

Repairs made:

- Master and runbook now say blocked execution is governance/process evidence only and downgrades to
  `BENCHMARK_CONSTRUCTION_ONLY`; it is not benchmark-quality evidence.
- Added benchmark promotion/downgrade criteria: held-out construction, held-out execution, baseline comparison,
  robustness, and benchmark-quality promotion.
- Added immediate failure/void conditions for answer-key leakage, scorer/label drift after outputs, hash mismatch,
  and comparator parity break.
- Added comparator role table: direct lower-bound, strong-prompt baseline, checklist baseline, memory/reset
  baseline, thin-wrapper baseline, product/controller out-of-scope blocked comparator class.
- Added same-surface parity requirements: model/version or surface-class rationale, retry budget, context/window
  budget, tool permissions, wrapper behavior, scorer visibility, prompt/checklist text, trust context, output root,
  and run manifest schema.
- Added frozen execution environment record requirements: model/subagent surface ID, model version if exposed,
  effort setting, wrapper/harness path, permission/tool surface, sandbox/trust context, retry policy, context
  inputs, output root, scorer hash, timestamp/operator, non-claim boundary.
- Added tuning-freeze rule: no prompt/checklist/scorer policy changes after held-out-facing signals, including
  leakage-test outputs.
- Phase 03/04 primary criteria now say execution blockers are blockers only, not benchmark-quality evidence.
- Phase 06 audit must include promotion/downgrade table and cannot count blocked execution as benchmark-quality
  evidence.
- Phase 07 must distinguish executed evidence from blocked governance/process lanes.
- Approval gates are separate: Claude disclosure approval does not authorize subagent execution; subagent
  execution does not authorize baseline execution; neither authorizes product/controller runtime.

Question: Do these repairs resolve the material R1 blockers well enough to resume at the Phase 03 subagent
execution approval gate, assuming human approval is still required before subagent execution?

Findings first. End with exactly:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
