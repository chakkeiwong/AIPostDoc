# DATA-DEEP-22 Packet: Auxiliary Spread And Rate Worlds

Date: 2026-05-19
Operation id: `OP-128`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-AUXILIARY-SPREAD-RATE-WORLDS-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation turns extra local CSV spread/rate columns into explicit auxiliary worlds. It prevents
`BAASpread`, `ACMTP10`, and `R10obs` from silently replacing the YAML default `GZSpread` or `FFR`
rows.

## Local Auxiliary Column Witness

Bounded scan of `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`:

| Column | YAML default row? | Min | Max | Zero rows | World status |
| --- | --- | ---: | ---: | ---: | --- |
| `BAASpread` | no | 0.241666667 | 1.396666667 | 0 | auxiliary spread robustness world |
| `GZSpread` | yes | 0.153158333 | 1.928091667 | 0 | default credit spread row |
| `ACMTP10` | no | -0.27819679 | 1.225088613 | 0 | auxiliary term-premium world |
| `R10obs` | no | 0.3725 | 3.96 | 0 | auxiliary long-rate world |
| `FFR` | yes | 0.018333333 | 4.445 | 0 | default policy-rate row |

## World Decisions

| World | Verdict | Reason |
| --- | --- | --- |
| `DEFAULT-GZSPREAD` | `admitted_contract` | YAML observable block names `GZSpread` |
| `BAA-AS-GZ-REPLACEMENT` | `rejected_without_explicit_world_label` | no YAML default observable match |
| `ACMTP10-AS-TERM-PREMIUM-ROBUSTNESS` | `expanded` | column exists but needs separate measurement world |
| `R10OBS-AS-LONG-RATE-ROBUSTNESS` | `expanded` | column exists but not default FFR row |
| `ALL-SPREAD-RATE-COLUMNS-DEFAULT` | `rejected` | would silently expand observation dimension |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| extra spread/rate columns are errors | `rejected` |
| extra spread/rate columns are default observations | `rejected` |
| extra spread/rate columns are explicit robustness worlds | `admitted_with_world_label` |

## Chapter Readiness Delta

Data readiness improves to:

```text
auxiliary_spread_rate_worlds_materialized_default_vector_protected
```

This makes the data chapter more useful because it explains alternative measurement worlds without
polluting the default observation contract.
