# BGS D369 Plan: Appendix K Full-54 Status And Next Debug

Date: 2026-07-03 HKT

## Objective

Integrate D361-D368 Appendix K evidence into a scientific status and next-debug
packet. D369 should answer:

1. What has been solved for Appendix K?
2. What remains blocked for committee/final-report claims?
3. Which parameter families explain the D368 full-54 incoherence?
4. What is the next source-backed debugging move?

D369 is a classification and report-integration step. It does not run MCMC,
create final BGS truth claims, or claim Appendix K replication.

## Starting Evidence

- D361 found a finite source-root-guarded Appendix K candidate.
- D362 produced a regularized SVD selected proposal; raw selected precision was
  not PD.
- D363 passed selected-subspace sampler smoke.
- D364 supported selected 18-dimensional posterior mechanics.
- D365 showed naive full-54 random proposal failure due to root-gap rejects.
- D366 repaired the full-54 proposal with root-block movement.
- D367 passed full-54 sampler smoke.
- D368 showed full-54 mechanics are viable but incoherent by split-chain proxy:
  only `8/54` dimensions passed, so no full-54 convergence claim is allowed.

## Evidence Contract

Question: What is the honest Appendix K scientific status after D361-D368?

Primary pass criteria:

- Summarize D361-D368 as a coherent ladder from finite candidate to full-54
  incoherent posterior mechanics.
- Classify D368 failing dimensions by economic/numerical family.
- Preserve the `pac`, `lamb_cbl`, `rho_z`, `rho`, `LEV`, `sig_l`, root-pair,
  and broad nominal/persistence caveats.
- State exactly what can and cannot be claimed in the committee report.
- Nominate the next debug target with evidence.

Veto diagnostics:

- Treating D368 as full posterior convergence.
- Hiding the `8/54` R-hat proxy failure.
- Reporting only artifact paths without scientific interpretation.
- Claiming Appendix K replication or final BGS truth.

## Skeptical Plan Audit

The temptation after D367 is to overclaim "full-54 sampler works." D368
prevents that: mechanics work, coherence does not. D369 must therefore produce
a human-readable scientific status, not another sampler run or governance-only
ledger.

Audit verdict: pass. Execute status integration and next-debug classification.

## Planned Steps

1. Load D361-D368 result artifacts.
2. Extract key metrics and failure rows.
3. Classify D368 R-hat failures by parameter family.
4. Write a senior-PI-readable status memo and committee-report insertion.
5. Write a next-debug recommendation: transformed/block full-54 sampler versus
   reporting full-54 incoherence as a blocker.
6. Preserve artifacts and route matrix.

## Stop Conditions

- Stop as blocked if D368 result or diagnostic tables are missing.
- Stop if the status cannot be stated without overclaiming.
