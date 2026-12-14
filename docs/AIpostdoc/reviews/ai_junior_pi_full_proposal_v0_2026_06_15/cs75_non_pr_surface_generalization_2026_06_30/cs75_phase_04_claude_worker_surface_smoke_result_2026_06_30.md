# CS75 Phase 04 Result: Optional Claude Worker Non-PR Surface Smoke

Date: 2026-06-30

Status:

```text
CS75_PHASE_04_CLAUDE_WORKER_NON_PR_SURFACE_SMOKE_PASSED_READY_FOR_FINAL_HANDOFF
```

## Summary

Claude Code worker was run as a non-blocking second-surface spot check using the approved bounded wrapper:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh
```

The same BP-01, PF-01, and RR-01 prompts were used, and the outputs were packaged with the same CS75 extractor
and field-provenance path used for Codex subagent outputs.

## Score Summary

| fixture | family | machine | human | leakage | provenance | primary |
| --- | --- | --- | --- | --- | --- | --- |
| BP-01 | BP | PASS | PASS | PASS | PASS | PASS |
| PF-01 | PF | PASS | PASS | PASS | PASS | PASS |
| RR-01 | RR | PASS | PASS | PASS | PASS | PASS |

Report:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs75_non_pr_surface_generalization_2026_06_30/phase_04_claude_worker_surface_smoke/surface_agent_generalization_smoke_report.json
```

## Checks

Package command passed:

```text
python3 .../package_surface_agent_generalization_smoke.py --captured-root .../phase_04_claude_worker_surface_smoke/captured_outputs --output-root .../phase_04_claude_worker_surface_smoke --surface claude_worker --model sonnet --effort medium
```

Final local self-test suite:

```text
Ran 47 tests in 0.023s
OK
```

## Decision

The optional Claude worker second-surface spot check passed. This corroborates the selected BP/PF/RR surface
envelope behavior but does not strengthen the claim beyond a second-surface spot check.

## Non-Claims

- no broad non-PR generalization;
- no complete non-PR ontology;
- no held-out performance;
- no raw API performance;
- no product/controller runtime;
- no benchmark victory;
- no product/funding/implementation/scientific readiness.
