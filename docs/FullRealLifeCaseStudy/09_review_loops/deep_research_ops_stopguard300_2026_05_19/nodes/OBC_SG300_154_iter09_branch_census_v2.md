# OBC-SG300-154: Iteration-9 OBC Branch Census V2

Selected node: `CH-OBC-RUNTIME-SEMANTICS-03`
Primary node: `OBC-SG300-C80`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Diagnostic `.mod` portfolio and OBC/runtime
Review target: `mod_candidate_promotion`

## Research Question

How should the existing iteration-9 OBC diagnostic branches be ranked after the source semantics map
and product-zero counterexample?

## Branch Census

| Branch | Candidate world | Status | Use | Promotion limit |
| --- | --- | --- | --- | --- |
| `bgs-branch-iter09-obc-placeholder` | source placeholder `r=rn` | `placeholder_hides_constrained_regime_without_runtime` | best source-file witness for pydsge-style placeholder semantics | not ordinary unconstrained policy; needs runtime inspector |
| `bgs-branch-iter09-obc-max` | literal `r=max(x_bar,rn)` | `unsupported_literal_max_fail_closed` | best mathematical max witness and fail-closed parser test | unsupported literal function; not runtime validation |
| `bgs-branch-iter09-obc-product` | product-zero equality | `arithmetic_complementarity_artifact_incomplete_without_inequalities` | useful arithmetic complementarity fixture | incomplete without inequality metadata |

## Ranking

| Rank | World | Reason |
| ---: | --- | --- |
| 1 | placeholder-with-runtime-metadata | matches YAML/pydsge source pattern but requires runtime evidence |
| 2 | literal-max-fail-closed | preserves mathematical object and blocks silent translation |
| 3 | product-zero-plus-inequality-metadata | viable only if inequalities are carried outside the equation |
| pruned | product-zero-alone-is-OBC | counterexample in OP-153 |
| pruned | placeholder-is-unconstrained-policy | contradicts paper max and pydsge context |

## Claim Delta

The OBC branch portfolio is now ranked for documentation, but no diagnostic `.mod` branch is promoted
to runtime-ready status.
