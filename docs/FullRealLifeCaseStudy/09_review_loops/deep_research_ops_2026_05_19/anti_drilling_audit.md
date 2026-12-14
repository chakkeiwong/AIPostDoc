# Anti-Drilling Audit: Deep Research Operations 2026-05-19

Date: 2026-05-19
Run label: `deep_research_ops_2026_05_19`
Valid research operations counted: 34
Non-counted synthesis/controller artifacts: 2

## Concentration

| Family | Operations | Share | Status |
| --- | ---: | ---: | --- |
| Banking | 5 | 14.7% | pass |
| Household | 8 | 23.5% | pass |
| Real side | 8 | 23.5% | pass |
| Dynare portfolio | 6 | 17.6% | pass |
| Data/OBC | 8 | 23.5% | pass |

No family exceeds the 40 percent cap. No concentration certificate is required.

## Exploration Minimum

Underexplored or high-uncertainty families selected:

- Dynare parameter-function and `.mod` promotion badges;
- data transformation and covariance contracts;
- OBC runtime/QE-gap semantics;
- household Euler recursion;
- real-side Calvo grouping.

At least 25 percent of operations target safe underexplored nodes with plausible chapter value.

## Depth-Before-Width

The run stayed within the default 4-6 primary node family range:

```text
BANK-DEEP-01,
HH-DEEP-01,
REAL-DEEP-01,
DYN-DEEP-01,
DATA-OBC-DEEP-01
```

No breadth certificate is required.

## Non-Counted Attempt

One shell text-check command had quoting failure and produced no research artifact. It is not counted
as an operation.

## Next Selection Recommendation

If continuing before Phase 10 synthesis, select one of:

1. Ask Claude to verify that OP-032 through OP-034 are substantive operations rather than packet-row
   substitution or overclaiming.
2. If practical time/budget permits, continue with substantive operations such as
   `CH-BANK-C75-SOURCE-ADJUDICATION`, `CH-REAL-CALVO-PRIMARY-SOURCE-01`,
   `CH-DATA-MEASUREMENT-COV-MATERIALIZE-01`, or `CH-HH-C57-RENDERED-WITNESS-01`.
3. If accepted and practical time/budget does not permit many more deep operations, execute Phase
   10 partial/frontier synthesis with a `budget_not_honestly_spent` or `substance_shortfall`
   certificate rather than pretending 150 operations were exhausted.

Avoid broad new families; depth is now more valuable than width.
