# Senior PI Plain-Text Readout: Validated Restricted BGS Endpoint

Date: 2026-06-27

## One-Sentence Verdict

Accept the D127/D128 restricted resolved-or-blocked endpoint as the current
final BGS report, unless the desired claim class changes.

## What We Have

We have a package-local restricted BGS candidate that can be run and diagnosed.
The restricted posterior lane has two complete independent `64 x 8192`
replicates:

| seed | steps | walkers | dimension | finite | acceptance | min steps over 50 tau |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| 12511 | 8192 | 64 | 45 | yes | 0.1910 | 0.8125 |
| 12512 | 8192 | 64 | 45 | yes | 0.1894 | 0.5010 |

The two-replicate comparison passed the restricted report gate:

- finite and moving;
- acceptance above floor;
- tau-reportable;
- best log-probability spread below veto threshold;
- parameter-spread compatibility passed.

D128 validated that the referenced code, posterior, and report artifacts exist.

## What We Do Not Have

We do not have:

- active `lamb_cbl` repair;
- full 54-parameter BGS model;
- posterior strong/convergence claim;
- shock extraction;
- counterfactual readiness;
- QE/CBL headline replication;
- unique final BGS truth.

## Why The Restricted Endpoint Is Legitimate

The active `lamb_cbl` problem is not an ordinary runtime problem. D118/D120
separate it as a model-design/identification boundary issue. Any active-CBL
repair must specify five objects:

1. contemporaneous bank-incentive CBL effect;
2. lagged old-bank CBL cashflow;
3. CBL AR(1) state process;
4. CBL observable/measurement equation;
5. `NU_CBL`/shadow-value recursion and prior/support contract.

No source-backed runtime branch currently resolves all five. Therefore the
fixed-low `lamb_cbl=0.149` restricted lane is a defensible final
resolved-or-blocked endpoint.

## Junior-PI Recommendation

Accept the restricted endpoint now.

Choose another branch only if you want a stronger claim:

| stronger branch | choose only if |
| --- | --- |
| strong posterior protocol | you need posterior moments or economic interpretation beyond diagnostics |
| active `lamb_cbl` restoration | you want full active CBL reconstruction despite D120 blocker |
| shock/counterfactual gate | you want figure/policy replication for a chosen restricted family |

## Recommended Acceptance Statement

```text
I accept the D127/D128 restricted resolved-or-blocked endpoint as the current
final BGS report. I do not accept it as unique full BGS truth or as evidence of
active-CBL/full-54/shock/counterfactual readiness.
```
