# DYN-SG300-075: Value Trace Tool Requirement V3

Date: 2026-05-19
Operation id: `OP-075`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-02`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Tool design and Dynare diagnostic portfolio
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-DYNARE-VALUE-TRACE-EMITTER-03`

## Original Failure

Diagnostic branches can pass parse/count/timing while using placeholder parameters that are not
source-calibrated. Prior tooling exposes symbol tables and timing but not a full source-value trace.

## Attempted Remedy

This run wrote a manual trace slice for gate-critical values in iter07-b.

## Result Of Remedy

The no-promotion certificate is sharper: exact objects requiring source materialization are listed.

## Remaining Failure

There is still no implemented source-value trace emitter that materializes YAML parafuncs, ordered
dependencies, branch placeholders, deltas, and badge consequences.

## Needed Capability

Owner MCP/skill: `DynareMCP`.

Schema/API need:

```text
candidate_mod_path
yaml_path
object
source_formula
ordered_dependencies
source_value
branch_value
delta
badge_implication
missing_dependency_certificate
claim_limit
```

## Acceptance Test

Given `bgs_rnk_exo.yaml` and iter07-b `diagnostic_candidate_mod.mod`, emit trace rows for
`gamma`, `beta`, `betabar`, `R`, `RB`, `RCBL`, `OM`, `KB_Y`, `BB_Y`, `D_Y`, and `N_Y`, or reject
source-calibration promotion with exact missing dependencies.
