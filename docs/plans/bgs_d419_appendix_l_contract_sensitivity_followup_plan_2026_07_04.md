# BGS D419 Appendix L Contract Sensitivity Follow-Up Plan

Date: 2026-07-04 HKT

## Objective

Continue after D418 without treating the phase result as overall completion.
D419 asks whether the finite Appendix L approximation can be made locally less
monotone by source-backed revisions to the underclosed private-loan quantity,
aggregation, and debt-stabilizer contracts. If not, D419 must write a stronger
Appendix L blocker certificate for the committee report.

## Skeptical Plan Audit

Wrong-baseline risk: high. The baseline is the D402 source-preferred Appendix L
candidate evaluated at the D415 candidate vector, not the older no-runtime
Appendix L certificate and not the benchmark BGS model without borrowers.

Proxy-metric risk: high. A higher posterior kernel is not promotion. Local
profile gains are only a diagnostic for whether a contract hypothesis reduces
the known monotone geometry.

Hidden-assumption risk: high. `BBP_Y`, `BMP_Y`, the patient/borrower aggregate
split, and `theta_debt/gamma_debt` are not printed in the public Appendix L
source. They must be treated as package-local hypotheses with nonclaims.

Command-answerability risk: medium. A bounded grid can answer whether small
contract revisions reduce the local monotone pressure, but it cannot establish
the author implementation, a posterior mode, or replication of Table L.8 or
Figures L.16--L.17.

Audit verdict: proceed only with package-local bounded diagnostics anchored in
D391 underclosed contracts. Forbid blind `theta` or shock-variance climbing.

## Default And Assumption Audit

Baseline vector: D415 Appendix L candidate vector. Provenance: D415 boundary
plateau classifier. Justification: it is the latest finite Appendix L
candidate. Failure mode: it may already sit away from the printed Table L.8
posterior region. Early diagnostic: compare local profile gains after each
contract variant. Promotion status: baseline only.

Private-loan scale grid: small values around the D402 local `0.10` share.
Provenance: D391 says public Appendix L omits the private-loan stock scale and
D402 chose a small approximation. Justification: D418 showed scale `0.05`
materially changes the center likelihood. Failure mode: scale changes may fit
data mechanically without being author-equivalent. Early diagnostic: require a
drop in max positive profile gain, not just a better center. Promotion status:
hypothesis.

Debt stabilizer grid: bounded multiples of D402 `theta_debt` and `gamma_debt`.
Provenance: Appendix L states only a small stabilizing debt disutility; D391
flags missing numerical values. Justification: stabilizer controls borrower
debt stationarity. Failure mode: numerical regularization could mask the
missing contract. Early diagnostic: compare finite setup, center, and profile
gains. Promotion status: hypothesis.

Aggregation variant: mass-weighted split is the only directly source-implied
variant currently safe for runtime. Alternative splits require a displayed
derivation and are not runtime-authorized in D419. Promotion status:
deferred unless a derivation row is written first.

## Evidence Contract

Question: Do bounded, source-backed revisions of the omitted Appendix L
private-loan scale or debt-stabilizer contracts materially reduce the local
monotone geometry enough to justify a new repair node, or does public Appendix
L remain underclosed for posterior/output replication?

Baseline/comparator: D402 source-preferred YAML, D415 candidate vector, and
D418 scale/stabilizer results.

Primary criterion for repair-node viability: at least one finite variant must
reduce the maximum tracked positive profile gain below one third of the D418
baseline `theta_plus4` gain while not relying on a blind `theta` move and while
remaining source-contract justified.

Veto diagnostics:
- any source YAML/data/model edit;
- any unbounded optimizer, MCMC, posterior sampler, shock extraction, or
  counterfactual;
- any variant whose only support is a higher center likelihood;
- any claim of author-equivalence, paper error, or Appendix L posterior
  replication.

Explanatory diagnostics: center likelihood changes, finite/nonfinite status,
`theta`, `chi`, `rho_w`, selected shock profile gains, and whether gains remain
monotone.

Nonclaims: D419 does not establish an Appendix L posterior mode, covariance,
MCMC, Table L.8 replication, Figures L.16--L.17 replication, exact author code,
or final BGS completion.

Artifact preservation: D419 plan, bounded runtime script, TSV/JSON diagnostics,
hypothesis node card, phase result, and report/PDF patch if the evidence
changes the committee-facing Appendix L statement.

## Execution Steps

1. Reuse D418/D404 helpers under the historical pydsge environment:
   `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python`.
2. Build package-local variants only under the D419 folder.
3. Test a bounded scale/stabilizer grid around the D402 approximation and D418
   best scale result.
4. Do not runtime-test a new aggregation split unless a same-folder derivation
   row is written first and it stays within source-implied aggregation.
5. Classify each result as repair-candidate, sensitivity-only, or blocker
   evidence.
6. Patch the committee report in human-readable prose, not governance language,
   if D419 strengthens or changes the Appendix L conclusion.
7. Rebuild the PDF and extract/check text when the report is patched.

## Stop Conditions

D419 may close only after a bounded diagnostic or a true blocker certificate.
D419 closure is not overall BGS completion. After D419, continue to the next
committee-submission gap unless the final code/report gates pass, every safe
frontier has a true blocker certificate, a genuine PI decision boundary is
reached, or environment/permission failures prevent all safe work.
