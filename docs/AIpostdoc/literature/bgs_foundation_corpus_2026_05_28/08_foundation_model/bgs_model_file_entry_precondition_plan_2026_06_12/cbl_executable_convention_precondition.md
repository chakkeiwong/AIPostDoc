# CBL Executable Convention Precondition

Date: 2026-06-12

## Current Status

The CBL source-static note supports a coherent source-static liquidity role:

```text
bank balance-sheet support
incentive-constraint relaxation
old-bank net-worth spread term
liquidity process
aggregate QE identity
observable row
```

The unresolved issue is executable convention:

```text
level versus GDP ratio versus parser-scaled percentage
```

## Future Entry Requirement

Before a future model-file entry gate can pass, it must include a CBL convention note with:

| field | required content |
| --- | --- |
| token meaning | whether the future model token represents a level, GDP ratio, percentage, or parser-scaled observable |
| row scope | which CBL rows use that token and whether any row divides by output |
| source anchors | BGS C.27/C.41/C.71/C.76/C.81 and YAML witness rows cited as witnesses |
| diagnostic later | smallest static or runtime check that would expose a scaling mismatch |
| non-claim | no empirical validation, no executable readiness, no corrected BGS model |

## Fail-Closed Rule

If the future gate uses CBL while leaving the convention implicit, it fails as:

```text
cbl_executable_convention_unspecified
```
