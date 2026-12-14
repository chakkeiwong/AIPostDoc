# XPKG-DEEP-04 Packet: Tool Requirement Delta After Stopguard

Date: 2026-05-19
Operation id: `OP-134`
Primary node: `XPKG-DEEP-01`
Selected node: `CH-XPKG-TOOL-REQUIREMENT-DELTA-AFTER-STOPGUARD-01`
Target chapter: tool-design lessons
Target class: `postdoc_substance`

## Operation Summary

This operation harvests the Stopguard150-specific tool-design delta. Earlier tool packets listed
requirements; this packet identifies what the later OP-121 through OP-130 work newly added to the
tool agenda.

## New Or Sharpened Tool Requirements

| Requirement | New motivating failure | Required acceptance test delta |
| --- | --- | --- |
| QE/OBC source-object presence checker | iter07-b lacked `x_bar`, `phi_qeb`, `phi_qek`, and regime metadata | reject OBC/QE runtime or nonzero feedback promotion if source objects are absent |
| QE observable badge bridge | QE observable rows could masquerade as policy or likelihood readiness | emit hidden dependencies for source trace, OBC world, CBL scale, state order, and likelihood gates |
| solved-state manifest contract | row-class frontier needs timing/helper/expectation status | emit `state_name`, `state_index`, `timing_class`, `helper_status`, and `claim_limit` |
| auxiliary-world label validator | extra CSV columns could silently expand default observation vector | reject default-vector promotion for columns without YAML observable role or explicit robustness world |
| no-promotion certificate checker | no-mod/no-likelihood certificates could be mistaken for success | require stop/continuation field and safe child frontier list |

## Tool-Design Claim Limits

| Claim | Status |
| --- | --- |
| Stopguard150 produced implemented MCP features | `rejected` |
| Stopguard150 sharpened MCP acceptance tests | `admitted` |
| tool requirement list is complete | `rejected` |
| tool requirements are executable next subplans | `admitted` |

## Chapter Readiness Delta

Tool-design readiness improves to:

```text
stopguard_tool_requirement_delta_materialized_acceptance_tests_sharpened
```

The AI-postdoc design chapter can now explain how sustained research operations feed back into tool
architecture rather than merely producing a list of complaints.
