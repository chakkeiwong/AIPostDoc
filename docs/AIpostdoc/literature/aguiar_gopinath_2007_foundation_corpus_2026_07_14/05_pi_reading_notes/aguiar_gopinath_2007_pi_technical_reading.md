# Aguiar-Gopinath (2007) PI Technical Reading

Date: 2026-07-14

Scope: Sections II-VI, equations (1)-(14), Tables 3-5, and the data/Solow
residual Appendix. This is an intake reading, not a completed citation-closure,
derivation, or replication verdict.

## Scientific Question And Mechanism

The paper asks why emerging-market business cycles have more volatile
consumption than output, strongly countercyclical net exports, and sudden
stops. Its mechanism is not an extra financial friction in the benchmark.
Instead, emerging economies receive relatively large shocks to the growth rate
of productivity. Because a growth shock permanently changes the productivity
level, permanent income rises more than current income: consumption rises
strongly, capital adjusts gradually, and net exports fall. A transitory level
shock instead mean-reverts and induces more saving. Consumption and net-export
behavior therefore help distinguish trend from transitory productivity shocks.

## Model Primitives, Timing, And Normalization

The economy is a representative-agent, single-good, single-asset small open
economy. Production uses beginning-of-period capital and current labor in a
Cobb-Douglas technology. There are two productivity states:

- `z_t`, a stationary AR(1) level shock; and
- `g_t`, a stationary growth-rate shock whose cumulative product `G_t`
  generates the stochastic trend.

The paper detrends a variable `x_t` by `G_{t-1}`, not `G_t`, so variables known
at `t-1` remain in the corresponding information set after normalization.
Preferences are Cobb-Douglas over consumption and leisure with CRRA curvature.
Capital accumulation includes a quadratic adjustment cost centered on steady
growth. International trade is restricted to one-period risk-free debt.

The resource constraint treats `B_t` as debt due at `t` and `q_t B_{t+1}` as
proceeds from new debt. The interest rate rises slightly with next-period
normalized debt. The household is assumed not to internalize the upward slope
of the loan supply. The paper says this device, taken from Schmitt-Grohe and
Uribe (2003), stabilizes the linearized asset position and is quantitatively
small at `psi=0.001`.

State variables are detrended capital, detrended debt, the transitory shock,
and the growth shock. Controls include consumption, labor, next capital, and
next debt. Output, investment, and net exports follow from technology and
resource identities. The model is log-linearized around a deterministic steady
state; nonstationary levels are reconstructed by multiplying by `G_{t-1}`.

## Estimation And Identification

The direct Solow-residual route decomposes the residual into permanent and
transitory components using Beveridge-Nelson logic. The paper emphasizes that
the estimated long-run variance share is highly sensitive to the truncation lag
with only about 25 annual observations, so direct univariate evidence is
inconclusive.

The structural route uses optimizing responses of consumption, investment,
and net exports. The most informative moments are consumption volatility and
the covariance/correlation of net exports with output. Output autocorrelation
and consumption-output correlation are less informative about the relative
shock variances alone; the latter helps identify trend-shock persistence.

Table 4 estimates progressively richer parameter sets by GMM:

- specification 1 matches output and consumption standard deviations;
- specification 2 matches output variance and net-export/output covariance;
- specification 3 adds trend-shock persistence using consumption/output
  covariance; and
- specification 4 estimates the full productivity block and adjustment cost
  from 11 moments.

When overidentified, the paper uses an optimal weighting matrix attributed to
Hansen (1982). The reported random-walk share is high for Mexico (0.88-1.13)
and lower for Canada (0.37-0.59) across specifications. These numbers are paper
results, not locally reproduced facts.

## Table 5 And Downstream Checks

Table 5 compares data moments with three model specifications. The paper's
important qualitative targets are excess consumption volatility and strongly
countercyclical net exports for Mexico, versus lower consumption volatility
and weak net-export cyclicality for Canada. Specification 1 matches two moments
by construction, so agreement on those cells is not out-of-sample validation.

The Solow-residual autocovariance check is more independent because the
structural parameters were not estimated directly on the measured residuals.
Even there, measurement is noisy and the paper uses 1.5-standard-error bands.
The sudden-stop exercise decomposes the entire observed residual path with a
Kalman smoother and feeds the inferred shocks into the model; its attribution
depends on both the residual data and estimated parameters.

## Data And Measurement

The business-cycle panel combines OECD, IFS, and Neumeyer-Perri data, applies
seasonal adjustment when detected, and HP-filters quarterly log series with
lambda 1600. Net exports are a GDP share. Solow residuals use output, labor,
and a perpetual-inventory capital stock with labor share 0.68. Mexico and
Canada use different employment/hour constructions and sample starts. The
annual random-walk exercise extends Bergoeing et al. data. These data objects
are not present in the current corpus, so empirical same-object and GMM
replication remain unavailable.

## Static Code Reading

The pinned third-party file maps production, both shock laws, utility, the
normalized resource constraint, debt price, capital/labor/bond FOCs, and
investment. Its beginning-of-period stock declaration and `G_{t-1}`
reaccumulation are consistent with the paper's timing convention on static
inspection.

It is narrower and numerically different from the paper's full method:

- it runs first-order Dynare IRFs for Figure 3;
- it fixes Table 4 specification-1 parameters and computes Table 5 moments;
- it replaces theoretical HP-filtered moments with a 100,000-period simulated
  series, creating Monte Carlo and seed dependence;
- it does not estimate GMM parameters or reproduce inference; and
- it does not contain the empirical data, residual validation, or sudden-stop
  smoother.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Aguiar-Gopinath as third target | three-case intake comparison | new open-economy and estimation topology with compact code | tractability mistaken for generality | preserve candidate/falsifier record | selection hypothesis |
| Pfeifer `.mod` as code witness | public pinned repository | closest captured executable model | third-party claim treated as author truth | source/code row audit | comparator candidate |
| Table 5 specification 1 as first possible surface | code scope and paper table | smallest paper/code overlap | two fitted cells overstate validation | classify fitted versus non-fitted cells | runtime hypothesis |
| first-order solution | paper Section III and code | common source/code method | historical implementation details differ | recover `agmodel.mod`; compare decision rules | source-supported method class, not runtime fact |
| 100,000-period simulation and HP lambda 1600 | third-party code | workaround for nonstationary theoretical HP moments | Monte Carlo error or filter initialization drives discrepancies | fixed seeds, repetition, analytical comparator | convenience implementation choice |
| `beta=1/1.02` | third-party code | plausible interest-rate convention | differs from printed Table 3 `0.98` | static two-value sensitivity before runtime | unresolved code convention |
| country mean growth `0.66%/0.73%` | paper Table 4 specification 4 and code comments | needed to reconstruct growth paths | imported into specification 1 without explicit table provenance | row-level parameter map | source-grounded but scope-sensitive |

## Three Evidence Ledgers

- Engineering correctness: paper and code hashes are durable; the `.mod` is
  statically readable; no execution evidence exists.
- Numerical validity: not assessed. No solver, residual, determinacy, moment,
  seed, or Monte Carlo diagnostics were run.
- Scientific interpretation: the trend-shock mechanism and estimation logic
  are source-supported; reported estimates remain paper claims.

## Strongest Alternative Explanation And Falsifier

The strongest alternative explanation is that trend shocks proxy for omitted
interest-rate variation, measurement error, or deeper frictions embedded in
the Solow residual. The paper discusses an interest-rate extension, but that
extension and its evidence are not in the current corpus. Evidence overturning
the narrow reconstruction would include a source-faithful analytical-moment
implementation that cannot reproduce the claimed qualitative Mexico/Canada
contrast under the paper's parameters, or a code audit showing the captured
model uses materially different timing or equations.

## Runtime Readiness Boundary

The source-only obligations for the selected diagnostic are closed:

1. SGU (2003) was technically read for the debt-elastic closure. Hansen
   (1982), Cochrane (1988), and Beveridge-Nelson (1981) are precisely deferred
   because the selected diagnostic does not estimate GMM, run the J-test,
   construct the random-walk share, or perform the decomposition.
2. Historical `agtrend.mod` was recovered and excluded as a 2004
   working-paper/GHH object. The distinct `agmodel.mod` filename remains a
   visible non-absence lineage ambiguity.
3. The first target is frozen to published-paper Mexico Table 5 panel A,
   specification 1. `sigma(y)` and `sigma(c)/sigma(y)` are fitted calibration
   checks; the remaining eight rows are diagnostics.
4. The baseline ladder separates paper printed theoretical moments, the static
   source equations, the excluded historical working-paper model, and paired
   paper-beta/code-beta simulated comparators. Analytical moments remain the
   stronger later comparator, not an object silently replaced by simulation.
5. Ten paired seeds, Monte Carlo intervals, filter/country/runtime settings,
   generated-copy allowlist, and first-veto stops are frozen in
   `07_derivation_notes/table5_spec1_runtime_evidence_contract.md`.

The only remaining pre-run obligation is explicit Tier C authority to create
the generated harness/model copies and execute the frozen 20-process CPU-only
graph. No model has been executed.

## Nonclaims

This reading does not establish exact replication, GMM correctness, data
identity, historical Dynare equivalence, numerical validity, runtime
feasibility, the paper's causal interpretation, or product readiness.
