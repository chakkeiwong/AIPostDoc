# Third-Case Candidate Comparison And Selection

Date: 2026-07-14

Decision: select Aguiar and Gopinath (2007) for milestone-09 intake.

## Comparator

The selection baseline is the two completed development cases:

- Hansen (1985): indivisible-labor RBC mechanism, capital-timing mismatch, and
  first-order simulated correlation reconstruction.
- Born-Pfeifer (2018): Calvo/Rotemberg nominal rigidities, source-definition
  conflict, second-order welfare runtime, and corrected-table comparison.

The third case must change both scientific mechanism and likely failure
topology while remaining tractable enough that intake can be assessed before
runtime.

## Candidates

| Candidate | Stable identity | Mechanism difference | Public evidence and tractability | Likely intake stress | Decision |
| --- | --- | --- | --- | --- | --- |
| Aguiar and Gopinath (2007), *The Cycle Is the Trend* | DOI `10.1086/511283` | small-open-economy consumption/saving under transitory versus stochastic-trend productivity | 35-page public paper; compact pinned Dynare reconstruction | paper uses analytical moments while public code uses simulated moments; historical `agmodel.mod` identity gap | selected |
| Garcia-Cicco, Pancrazi, and Uribe (2010), *Real Business Cycles in Emerging Countries?* | DOI `10.1257/aer.100.5.2510` | estimated richer small-open-economy model and long-horizon emerging-market evidence | paper identity is stable, but target is substantially more data- and estimation-dependent | data vintage, estimation, and model complexity would confound generic intake with access/runtime burden | rejected for this milestone; valid later stress case |
| Basu and Bundick (2017), *Uncertainty Shocks in a Model of Effective Demand* | DOI `10.3982/ECTA13960` | nonlinear uncertainty mechanism, effective demand, and generalized impulse responses | public paper/code routes are known, but meaningful evidence depends on nonlinear runtime conventions | perturbation order, GIRF simulation design, and state dependence would dominate an intake-only test | rejected for this milestone; valid later nonlinear stress case |

Guerrieri-Iacoviello was screened but not retained in the final three because
its occasionally binding constraint topology overlaps the existing BGS/OBC
lane more than the candidates above.

## Selection Argument

Aguiar-Gopinath is the smallest discriminating case. It adds open-economy
intertemporal allocation, stochastic growth, GMM identification, and a
paper/code analytical-versus-simulated-moment mismatch. Those are real new
normalization pressures, but the model and claimed Table 5 surface remain
small enough to inspect without executing code.

## Falsifiers

Selection should be reopened if the public code proves unrelated to the
paper's model, if the primary paper identity cannot be stabilized, if a
paper-specific controller branch becomes necessary merely to record intake,
or if the scientific target cannot be stated without unavailable proprietary
data. None of those conditions is currently established.

## Nonclaims

Selection does not establish that Aguiar-Gopinath is easy, replicable, correct,
runtime-ready, or the globally best third paper. Candidate metadata and public
availability do not count as technical reading for the rejected candidates.

