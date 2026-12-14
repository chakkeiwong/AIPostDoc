# HH-BANK-BRIDGE-04 Packet: Promotion And Pruning Test Table

Date: 2026-05-19
Operation id: `OP-094`
Primary node: `HH-BANK-BRIDGE-01`
Selected node: `CH-HH-BANK-PROMOTION-PRUNING-TESTS-01`
Target chapters: Household block; banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation converts the household/banking bridge blockers into a test table. The table states
which future evidence would promote, demote, prune, or keep open the major C.57/C.75 convention
worlds.

## Test Table

| Test id | Target world | Evidence to gather | Promote if | Prune if | Current status |
| --- | --- | --- | --- | --- | --- |
| `T-HH-01` | household multiplier current-trend world | primitive derivation from utility/budget to C.52/C.57 | derives `h/gamma` normalization and C.52 return sign | derives rendered `h*gamma` under same variables or exposes missing transform | `blocked` |
| `T-HH-02` | rendered C.57 source-generation world | source TeX or source-generation rule | shows rendered `h*gamma` intentional and mapped to distinct variables | shows rendering/transcription/source-generation mismatch | `blocked` |
| `T-BANK-01` | YAML-minus C.75 world | derivation from `Lambda_t/Lambda_{t-1} R^d_t=1` to C.75 | uses same `Omega` ratio and `rd` sign as YAML | source defines inverse ratio in C.75 | `dominant_but_not_final` |
| `T-BANK-02` | inverse-SDF C.75 rescue | source definition for C.75 `Omega` convention | source uses `Lambda_{t-1}/Lambda_t` or equivalent inverse object | source uses `Lambda_t/Lambda_{t-1}` consistently | `live_child` |
| `T-BANK-03` | deposit-sign reversal rescue | C.53/C.74/C.75 sign convention audit | C.75 uses a sign-reversed `rd` relative to C.53/C.74 | C.53/C.74/C.75 share the same `rd` sign | `low_rank_child` |
| `T-XPKG-01` | final typo/paper-error claim | source TeX, source-generation, or author/source evidence | competing convention worlds pruned and rendered/source mismatch explained | any coherent convention world survives | `blocked` |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| blocked bridge is vague | `rejected` |
| future evidence requirements are testable | `admitted` |
| blocked status is a finish line | `rejected` |
| next safe research child | `specified_by_test_table` |

## Chapter Readiness Delta

Household/banking bridge readiness improves to:

```text
promotion_pruning_tests_materialized_for_c57_c75_worlds
```

The bridge now has an executable research agenda rather than a static list of blockers.
