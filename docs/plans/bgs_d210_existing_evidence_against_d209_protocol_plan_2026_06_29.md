# BGS D210 Existing Evidence Against D209 Protocol Plan

## Objective

Apply the D209 accepted-amplitude known-truth protocol to the evidence already
available from D198, D207, and D208. The goal is to determine whether existing
evidence already supports a bounded deterministic preflight for the limited
B16 bridge, and which protocol rows still require new runtime work.

## Skeptical Plan Audit

Audit verdict: pass for bounded evidence classification.

This plan does not execute posterior/MCMC and does not create new synthetic
paths. It prevents two overclaiming errors: treating a deterministic preflight
as posterior validation, and treating limited-B16 evidence as final-BGS
evidence.

Material risks checked:

- wrong baseline: use D209 protocol as the criterion and D198 as the corrected
  scale-consistent evidence;
- proxy metric drift: D198 truth dominance and pydsge-Dynare likelihood parity
  can pass deterministic preflight rows, but cannot close posterior validation;
- missing stop condition: stop after row classification;
- hidden assumption: the candidate surface is still limited B16;
- artifact mismatch: output machine-readable protocol-row classifications and
  a senior-PI interpretation.

## Evidence Contract

Question: Which D209 protocol rows are already satisfied by existing evidence,
and which rows remain blockers for committee submission?

Baseline: D209 verdict
`D209_PROTOCOL_READY_FOR_BOUNDED_RUNTIME_PREFLIGHT_NOT_VALIDATION_CLOSURE`.

Primary criterion:

- D210 may classify deterministic limited-B16 preflight as passed only if
  D198 shows scale-consistent truth dominance over declared comparison points,
  pydsge-Dynare selected likelihood residuals remain below the D209 tolerance,
  and D208's dirty Dynare teardown is explicitly kept as an automation
  limitation rather than a clean-pipeline claim.

Veto diagnostics:

- D198 rows missing;
- scale-consistent truth is beaten by declared D196/D197 comparison points;
- likelihood residual exceeds `1e-3`;
- dirty Dynare teardown is treated as clean automation;
- posterior/equivalent validation is reported as closed.

Nonclaims:

- no posterior/MCMC validity;
- no final BGS truth;
- no committee submission readiness;
- no publication-grade synthetic recovery;
- no full-amplitude B16 DGP certification.

## Required Artifacts

- D210 protocol-row classification TSV;
- D210 result JSON;
- D210 phase result and gap ledger;
- D210 senior-PI readout and node card;
- master-program update;
- report refresh if the result changes reader-facing clarity.
