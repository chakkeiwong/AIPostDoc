# BGS D418 Appendix L Source-Contract Revision Audit Plan

Date: 2026-07-04 HKT

## Objective

Continue after D417 by auditing the Appendix L finite approximation against the
official Appendix L source contracts and the D415 monotone-boundary evidence.
The aim is to decide whether a source-backed repair node exists before any
further runtime, or whether Appendix L should receive a stronger
underclosed-contract blocker certificate.

## Skeptical Plan Audit

Wrong-baseline risk: high. D418 must use the source-preferred D402/D415
Appendix L candidate and the official RES appendix text, not the older no-run
certificate or the baseline non-borrower YAML.

Proxy-metric risk: high. D415 log-probability improvements cannot be treated
as promotion criteria. They only localize unfinished geometry.

Hidden-assumption risk: high. The candidate's private-loan quantity scale,
aggregate consumption/labor split, and debt-stabilizer constants are local
approximations, not source facts. Treat them as hypotheses.

Command/artifact-answerability risk: low for the first audit: source rows,
candidate YAML rows, and D415 profile rows are enough to classify repair
legitimacy. Runtime is forbidden unless a source-backed repair hypothesis is
created first.

Audit verdict: proceed with source/code inspection and hypothesis-node
classification. Do not run optimizer, MCMC, posterior, shock extraction, or
counterfactuals in this audit.

## Evidence Contract

Question: Are the D415 monotone directions likely caused by a repairable
Appendix L contract omission in the package-local approximation, or by an
underidentified source-omitted contract that should block posterior/output
claims?

Baseline/comparator: official Appendix L text, D391 contract rows, D402
source-preferred candidate, and D415 boundary/plateau profiles.

Primary criterion: a repair node is legitimate only if it has a specific
source/code anchor and changes one of the underclosed contracts named by D391:
private-loan stock scale, borrower aggregation, measurement equation, or debt
stabilizer. A pure likelihood-climb around `theta` is not legitimate.

Veto diagnostics: if the proposed repair changes source YAML/data/model files,
relies only on optimizer improvement, or lacks a source/code anchor, reject it.

Explanatory diagnostics: mapping from D415 monotone directions to official
posterior Table L.8 and to D391 open contracts.

Nonclaims: D418 does not establish an Appendix L posterior mode, covariance,
sampler, Table L.8 replication, Figure L.16--L.17 replication, exact author
code, paper error, or final BGS completion.

Artifacts: source-contract audit table, hypothesis-node table, phase result,
and master-program continuation row.

## Execution Steps

1. Compare D415 centers and monotone directions with Table L.8 where the
   printed source has matching parameters.
2. Compare D402 candidate YAML contract choices with D391 open contracts.
3. Classify candidate repair nodes:
   - source-backed bounded test;
   - underclosed-contract blocker;
   - forbidden blind optimization.
4. If a source-backed bounded test exists and is package-local, run only that
   bounded diagnostic. Otherwise write a blocker certificate and route to the
   next final-gate frontier.

## Stop Conditions

D418 may stop only after writing the audit and either executing a legitimate
bounded repair test or certifying that no source-backed local repair exists.
A phase result is not overall BGS completion.
