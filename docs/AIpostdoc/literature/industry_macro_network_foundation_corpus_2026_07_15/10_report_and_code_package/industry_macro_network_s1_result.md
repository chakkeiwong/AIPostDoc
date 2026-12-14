# Industry-Macro Production-Network S1 Result

Date: 2026-07-15

Status: `HISTORICAL_EXPLORATORY_TOY_BASELINE_PASSED_NOT_DSGE_FOUNDATION`

## Scope Reset

The numerical result below remains valid for its stated toy production-network
system. It was produced before a proper industry-DSGE literature survey and must
not select the broader research question, DSGE benchmark, calibration, or model
architecture. The active next step is literature integration under
`docs/plans/industry_dsge_problem_understanding_and_literature_program_2026_07_15.md`,
not S2 data calibration.

## Result

The first executable model is complete. It is a three-industry implementation
of the restricted Foerster-Sarte-Watson dynamic block, combined with static
input-output demand and unit-cost tools. It separates a supplied common
productivity innovation from sector-specific innovations, propagates them over
the production network, and reports industry responses, aggregate impact, and a
matched zero-network comparison.

This answers the first bounded question: production links can be represented in
a coherent, testable simulation rather than treating industries as independent.
It does not yet answer how large these channels are in observed economies, and
it is a source-aligned reconstruction rather than an exact paper replication.

## Model Contract

The input matrix uses

```text
A[i,j] = input share supplied by industry i and used by industry j.
```

The executable dynamic block is

```text
Pi  = (I-A')^-1
Phi = Pi diag(kappa)
X_0 = Pi epsilon_0
X_h = Phi X_(h-1).
```

The direct comparator sets `A=0` with identical shocks, capital shares,
aggregation weights, and horizon. `total - direct` is the network contribution;
it includes downstream spillovers and any feedback to the initially shocked
industry, not a separately identified causal mediation estimate.

Static tools use

```text
x = (I-A)^-1 f
p = -(I-A')^-1 a,
```

where the cost result holds primary-factor prices fixed. These tools are
partial-equilibrium counterfactuals, not the full FSW model.

## Numerical Result

The illustrative industries are Energy, Manufacturing, and Services. Their
shares and labels are convenience fixtures rather than estimates.

| Scenario | Aggregate impact, network | Aggregate impact, independent industries | Network contribution |
| --- | ---: | ---: | ---: |
| common 1% productivity innovation | 1.4419% | 1.0000% | 0.4419 pp |
| Energy 1% productivity innovation | 0.2920% | 0.1500% | 0.1420 pp |

The common-shock response decays from 1.4419% on impact to 0.4293% after one
period. The Energy-shock response decays from 0.2920% to 0.1180%. These paths
are consequences of the toy `A` and `kappa`; they are not empirical IRFs.

A 0.01-unit illustrative final-demand increase for Manufacturing requires
gross-output changes of 0.002273 units in Energy, 0.011601 units in
Manufacturing, and 0.001183 units in Services. Without baseline quantity levels,
these static changes must not be read as percentages.
With primary-factor prices fixed, a 1% Energy productivity increase changes log
unit costs by -1.0709% in Energy, -0.2273% in Manufacturing, and -0.1036% in
Services. Energy's response exceeds 1% in magnitude because the fixture contains
an Energy self-input loop.

The aggregate impact-exposure vector is `Pi' w`: Energy 0.2920,
Manufacturing 0.4864, and Services 0.6636. These entries reproduce the aggregate
impact identity for any innovation. They need not sum to one under arbitrary
aggregation weights and heterogeneous input shares, so they are not claimed to
be the normalized Acemoglu influence vector.

## Diagnostics And Tests

| Check | Result | Interpretation |
| --- | ---: | --- |
| tests | 9/9 pass | equations, orientation, limits, accounting, decomposition, and vetoes checked |
| `rho(A)` | 0.286392 | static Leontief and cost systems pass the `<1` veto |
| `rho(Phi)` | 0.310867 | dynamic output-growth IRFs pass the `<1` veto |
| impact inverse residual | 2.22e-16 | numerical inverse identity holds to floating-point precision |
| fixed primary-factor residual shares | 0.57, 0.41, 0.50 | capital and intermediate shares leave a positive residual |

The asymmetric-chain test is the key orientation diagnostic. If industry 0
supplies industry 1 and industry 1 supplies industry 2, a productivity shock in
industry 0 propagates as `[1, 0.2, 0.06]`, while final demand for industry 2
requires upstream production `[0.06, 0.3, 1]`. Transposing `A` fails this test.

## Evidence Ledgers

| Ledger | What passed | What remains open |
| --- | --- | --- |
| engineering correctness | deterministic implementation; tests; CSV/JSON artifacts; run manifest | packaging as a public API is not needed yet |
| numerical validity | inverse residual and separate static/dynamic stability vetoes pass | conditioning and scale diagnostics for a real matrix |
| scientific interpretation | selected equations produce direct and network response decomposition | calibration, shock identification, empirical fit, and external validity |

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept S1 as the executable foundation | pass | all pass | toy shares may bear little resemblance to any economy | design S2 BEA/data-alignment contract | empirical or policy validity |
| retain the zero-network model as comparator | pass | identical shock and dynamic settings verified | it is a structural ablation, not necessarily the strongest forecast | add empirical comparators only when observables are selected | forecasting benefit |
| defer monetary and credit channels | not evaluated | absent-equation claim veto preserved | which macro factor should be prioritized after calibration | select by a concrete policy/research question after S2 | monetary or credit effects |

## Post-Run Red Team

The strongest alternative explanation for the larger network responses is
purely mechanical: the illustrative matrix was chosen to make propagation
visible. Passing tests proves faithful computation, not that production
networks materially explain observed industry movements. The conclusion would
be overturned as an empirically useful model if a source-aligned BEA
calibration fails accounting checks, produces negligible or implausible
responses, or does not improve a predeclared observable criterion over the
zero-network baseline.

The weakest evidence is the calibration: it is intentionally fictional. A
second limitation is that the recovered FSW article labels the Eq. (9) special
case “no labor” without unpacking whether labor's production share is zero or
labor choice is merely absent; the companion appendix and a tractable Horvath
full text were not recovered. S1 retains a fixed primary-factor residual and
does not claim the full derivation. The next run must not tune theory or
parameters to make attractive IRFs. It should first freeze data definitions and
test accounting, classification, and concordance.

## Run Manifest

- Git commit: `9e26921acb621f5edda190412b7b90fb360a8169`
- Command: `CUDA_VISIBLE_DEVICES=-1 python3 production_network_baseline.py --output-dir runs/three_industry_baseline --periods 12`
- Environment: Python 3.11.15, NumPy 2.1.3, conda `tfgpu`
- Compute: CPU-only; GPU devices intentionally hidden
- Data: `N/A`, illustrative calibration
- Seeds: `N/A`, deterministic linear algebra
- Wall time: approximately 0.1 seconds
- Plan: `docs/plans/industry_macro_network_scientific_utility_work_block_2026_07_15.md`
- Machine-readable manifest: `docs/AIpostdoc/literature/industry_macro_network_foundation_corpus_2026_07_15/08_foundation_model/runs/three_industry_baseline/run_manifest.json`
- Implementation: `docs/AIpostdoc/literature/industry_macro_network_foundation_corpus_2026_07_15/08_foundation_model/production_network_baseline.py`
- Tests: `docs/AIpostdoc/literature/industry_macro_network_foundation_corpus_2026_07_15/08_foundation_model/test_production_network_baseline.py`

## Superseded Proposed Milestone

download or transformation is treated as evidence, select and record:
The original result proposed S2 real-data calibration. That proposal is
superseded for the industry-DSGE lane. If calibration is later authorized after
the literature and benchmark gates, it must still select and record:
download or transformation is treated as evidence, select and record:

1. BEA table family and vintage;
2. producer/basic versus purchaser valuation and treatment of imports/margins;
3. commodity-to-industry make/use transformation;
4. a small defensible industry aggregation and concordance;
5. industry observables and frequency;
6. capital-share source and accounting treatment;
7. the empirical criterion against the zero-network comparator.

No official tables should be ingested for this model while the literature-first
no-build gate is active.
