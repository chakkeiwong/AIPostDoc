# Input Manifest: BGS cand_l64a_l68a_eq8a D5

Date: 2026-06-18

## Source Inputs

| input id | path | role |
| --- | --- | --- |
| `IN-D0D2-MOD` | `../bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/run/cand_l64a_l68a_eq8a.mod` | D0-D2 isolated candidate copy with active D5 commands |
| `IN-D0D2-CLOSE` | `../bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/close_record.md` | parser/preflight predecessor |
| `IN-D3D4-CLOSE` | `../bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_2026_06_17/close_record.md` | residual-only predecessor |
| `IN-LADDER-CONTRACT` | `../bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` | D0-D8 contract |

## Hashes

| file | sha256 |
| --- | --- |
| D0-D2 isolated source `.mod` | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| D5 isolated copy `.mod` | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |

## Input Boundary

The D5 copy is byte-identical to the D0-D2 isolated candidate copy. No equation, parameter,
initval, branch, or command edits were made.

The copied file contains older residual-only caution comments in its header. Those comments are not
the D5 authority. The active authority for this run is the D5 plan and this package, which permit
only:

```text
resid(1);
steady;
check;
model_diagnostics;
```

## Prior Context Not Used As Substitute

The 2026-06-14 all-eight ladder already reported parser/resid/steady/check/diagnostics survival for
all finite candidates. This D5 package does not borrow that result as its evidence. It reruns the
same-candidate D5 layer inside the newer D0-D4 lineage.

