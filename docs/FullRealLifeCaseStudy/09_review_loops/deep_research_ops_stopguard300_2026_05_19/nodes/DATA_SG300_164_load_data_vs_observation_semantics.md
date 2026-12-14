# DATA-SG300-164: Load-Data Versus Observation Semantics

Date: 2026-05-20
Operation id: `OP-164`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Data, measurement, and likelihood boundary
Review target: `node_execution`

## Research Question

Which data worlds survive after separating pydsge data loading from observation semantics?

## Candidate Worlds

| World | Description | Status | Reason |
| --- | --- | --- | --- |
| `W-load-is-likelihood` | CSV/YAML loading is enough for likelihood readiness | rejected | pydsge docs separate data loading from `obs`/`o_func` state-to-observable functions |
| `W-load-is-diagnostic` | CSV/YAML loading is a diagnostic data contract only | admitted | YAML observables and final CSV columns can be checked without solved-state functions |
| `W-obs-needs-state` | observation readiness requires state arrays and mapping | admitted | `obs` and `o_func` signatures take `state` as first argument |
| `W-oix-solves-order` | `oix` alone solves observation matrix | rejected | `oix` returns indices of names; it is not the state-space observation function |

## Claim Delta

The data branch now has an explicit world-pruning result. The correct branch-local claim is:
diagnostic data loading can be documented, but observation-matrix and likelihood claims require
state-to-observable artifacts.

## Child Nodes

- `DATA-STATE-VECTOR-ORDER-EMISSION-01`: emit solved-state ordering from a trusted representation.
- `DATA-O-FUNC-OBSERVABLE-MAP-01`: inspect or generate the actual state-to-observable map.
- `DATA-OIX-NAME-ORDER-CHECK-01`: verify name-index consistency after state mapping exists.
