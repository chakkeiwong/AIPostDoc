# CBL Entry Convention Check

Date: 2026-06-12

## Source-Static Convention

The entry convention for document-mode planning is:

```text
cbl = GDP-scaled central-bank liquidity process/observable token at the source-static planning layer
```

This follows the liquidity source-static note: the BGS source describes liquidity as a percentage
of GDP in the process/observable layer, and the YAML witness uses `cbl` in the liquidity process,
aggregate QE identity, and CBL observable rows.

## Remaining Executable Convention Flag

The old-bank net-worth row still carries:

```text
CBL_EXECUTABLE_CONVENTION_FLAG
CBL_LEVEL_VERSUS_GDP_RATIO_EXECUTABLE_CONVENTION_FLAG
```

Reason: the static source role and sign of the old-bank liquidity term are coherent, but the
future executable treatment of a row that divides `cbl` by output must be checked before any
runtime claim.

## Row Scope

| row family | source-static convention | entry status | future diagnostic |
| --- | --- | --- | --- |
| bank incentive / loan-supply with liquidity | liquidity relaxes the bank constraint | `SOURCE_STATIC_PLANNABLE_WITH_CBL_FLAG` | static unit ledger before authoring |
| old-bank net-worth liquidity term | liquidity enters through a lagged liquidity return spread | `SOURCE_STATIC_SIGN_AND_ROLE_PASS_WITH_CBL_FLAG` | compare GDP-scaled process token with any row that divides by output |
| liquidity process | `cbl` is GDP-scaled liquidity process token | `SOURCE_STATIC_PLANNABLE` | parser/runtime check only after separate authorization |
| aggregate QE identity | `cbl` enters aggregate QE quantity map | `MEASUREMENT_MAP_PLANNABLE` | measurement consistency check later |
| CBL observable | `CBL = cbl` witness is measurement-facing | `MEASUREMENT_ONLY` | no data/likelihood claim |

## Diagnostic Later

A later authoring or runtime plan must include a CBL unit ledger:

```text
CBL-DIAG-001: list every cbl occurrence and whether it is level, GDP ratio, percentage, or parser-scaled token
CBL-DIAG-002: check whether old-bank net-worth uses the same unit convention as the process and observable rows
CBL-DIAG-003: treat any mismatch as a veto for runtime/readiness, not as evidence against the economic mechanism
```

## Entry Verdict

```text
FEG-003_PASS_WITH_LIMITS_CBL_CONVENTION_STATED
CBL_EXECUTABLE_CONVENTION_FLAG_RETAINS_FORCE
NO_EXECUTABLE_CBL_SCALING_CLAIM
```

