# DYN-DEEP-13 Packet: Value-Trace Emitter Tool Requirement

Date: 2026-05-19
Operation id: `OP-070`
Primary node: `DYN-DEEP-01`
Selected node: `TOOL-DYNARE-VALUE-TRACE-EMITTER-01`
Target chapter: Tool-design lessons and Dynare diagnostic portfolio
Target class: `postdoc_substance`

## Operation Summary

This operation harvests the Dynare value-trace failure into an executable MCP/tool requirement. The
current artifact set has source formulas, branch placeholders, a mismatch ledger, and a badge
matrix, but no machine-readable source value trace that can be used to create or reject a
source-calibrated diagnostic `.mod` branch.

## Original Failure

The program repeatedly reached this state:

```text
diagnostic branch exists,
source formulas exist,
branch placeholder mismatches are known,
but no emitted source-calibrated value trace exists.
```

This allowed earlier runs to oscillate between "write another `.mod`" and "blocked by steady state"
without producing the discriminating artifact.

## Attempted Remedy

This run created:

- a gate-critical source/branch delta table;
- a source steady-value trace contract;
- a badge matrix;
- a renewed no-mod certificate.

## Remaining Failure

No tool has emitted the actual row-level trace:

```text
symbol -> YAML formula/literal -> dependencies -> numeric value -> branch value -> delta -> badge implication
```

## Required MCP Capability

Owner MCP: `DynareMCP`.

Capability name: `source_value_trace_emitter`.

Required inputs:

```text
yaml_path,
candidate_mod_path,
hypothesis_world_id,
required_symbols,
regime_assumptions,
normalization_assumptions
```

Required output fields:

```text
symbol,
object_type,
source_formula_or_literal,
ordered_dependencies,
source_value,
candidate_branch_value,
absolute_delta,
relative_delta,
match_status,
steady_vector_role,
badge_implication,
claim_limit
```

## Proposed Acceptance Test

Given:

- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`;
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`;
- required symbols `gamma, betabar, R, RB, RK, QB, KH, BH, LAMB_K, MU, OM, kappa, kappa_w`;

the tool must emit a table showing source values, branch placeholder values, match status, and badge
implications. It must fail if any emitted downstream object lacks a dependency trace.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| current run can honestly promote `.mod` without value-trace emitter | `rejected` |
| value-trace emitter is optional documentation | `rejected` |
| value-trace emitter is required for next source-calibrated `.mod` candidate | `admitted_tool_requirement` |

## Chapter Readiness Delta

Tool-design readiness improves to:

```text
dynare_source_value_trace_emitter_requirement_executable
```

This converts the `.mod` promotion blocker into an implementable DynareMCP acceptance test.
