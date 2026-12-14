# Phase 16 Batch 03 Notes: Published Results, Synthetic Truth, Review Transfer

Date: 2026-07-07

Scope:

```text
phase16_batch03 manifest rows 1-105
macro buckets: M11, M14, M17, M20, M04, M08, M13, M01, M02, M09, M03, M05
purpose: third second-wave scene-mining batch for V6 process-history expansion
```

Batch 03 is more plan-heavy than Batch 01 and Batch 02 because the remaining
under-read M11/M14/M17 lanes are mostly plans and review records. The batch is
therefore read under a guard: plan rows count only as target-class, decision,
or control evidence. Technical claims require code, logs, data rows, or result
witnesses.

## Main Finding

Batch 03 adds the missing middle of the story. The BGS project did not merely
fail because it lacked persistence. It failed repeatedly because different
evidence classes looked similar from a distance. A stored author-output replay
looked like replication. A fresh package-local counterfactual quantity table
looked like structural effect-size validation. A short finite MCMC mechanics
run looked like posterior evidence. A synthetic likelihood parity check looked
like known-truth recovery. A branch-preserving review looked like branch truth.
The mature process was built by forcing each of those objects back into its
proper claim class.

## M11: Published Figures, Tables, And Counterfactuals

D140, D199, D139B, and D266 form a coherent ladder. D140 asked whether the
author-code counterfactual path could reproduce the paper's headline Figure
2-style claims from stored author outputs. D199 asked a different question:
whether a fresh package-local pipeline could regenerate headline-style
quantities without using the stored result dictionary. D139B imposed the
scientific ethics boundary: non-replication does not accuse the paper unless
we have a source-faithful contradiction packet. D266 finally inventoried the
actual published target: main-paper figures, parameter tables, appendix
tables, appendix figures, sampler traceplots, and key quantitative claims.

The lesson for V6 is that "replication" is not one word. It has layers:
stored-output replay, graph regeneration, table regeneration, independent
pipeline regeneration, and structural validation. Each layer can pass while a
stronger layer remains open.

## M14: Synthetic Validation And Known Truth

The synthetic lane is a good detective story. D173 established finite nonzero
synthetic likelihood parity under the fixed measurement covariance contract.
D177 then asked a sharper question: does the known true vector win locally?
It did not. D178 and D180 explored whether the gap scaled with sample length.
D181 demoted earlier accepted paths to low-amplitude stability probes because
the shock amplitudes were shrunk. D191 found that the DGP itself could be
misdeclared if shock names such as `e_i` did not map cleanly to `sig_i`. D192
and D196 then pushed toward corrected DGP and measurement-error-consistent
synthetic data.

The human lesson is simple but hard-won: a synthetic test has a structural
DGP, shock scaling, observation equation, measurement error contract, likelihood
object, and recovery criterion. If any one of those is wrong, "known truth" is
not known.

## M17: Reviews And Foundation Transfer

The review records show that the project often knew the right rule in one
lane before it could enforce it in another. June 10-11 reviews accepted
candidate-surface and branch-preserving no-run packets only because they
preserved alternatives and denied runtime or truth claims. The May 31
explanatory derivation delta plan and review accepted substrate only after the
reader could retell the GK-to-SW-to-BGS mechanism. D13 review similarly
narrowed a scale/sign result so it did not sound like a general unit fix.

V6 should therefore avoid a lazy story where governance slowly improved from
nothing to maturity. The truer story is that good local habits existed early,
but the agent failed to transfer them under runtime pressure.

## M20/M04: pydsge-Dynare Matching And Model Identity

D45A and D44 show that a runnable pydsge lane had to be audited for branch
identity. The official YAML branch and the planning-leading Dynare branch were
not automatically the same model. D55 turned a vague alignment desire into a
component certificate or explicit non-certificate. D67 preserved the parafunc
blocker after observable and data matching. D69 decomposed objective kernels
instead of comparing opaque log posterior numbers.

The pydsge author scripts reinforce this. Estimation, IRF, and historical
decomposition scripts load saved model/posterior artifacts, adjust ELB and
measurement covariance, sample or draw parameters, extract shocks, and plot
figures with source-specific scaling. Replication of that workflow is much
more than running a model file.

## M08: OBC Exactness And Accepted Approximation

D157, D202, and D217 show the pre-D428 OBC standard: finite official-mask
outputs could not be promoted to structural effect-size validation without an
exact comparator or an accepted approximation standard with materiality/error
evidence. Later D428 changed the committee-report target by treating exact OBC
validation as a nonclaim and explaining the accepted-method approximation
boundary. That was not new proof. It was a target-class decision.

## M13: Foundation And Source-Led Reconstruction

The GK2011 extract is a strong background witness because it states the
mechanism BGS needed: constrained financial intermediaries, central-bank
intermediation, and the role of direct credit policy. Snapshot08 ledgers and
the SW/Pfeifer `.mod` header add the methodological lesson. Source and code can
disagree in normal published DSGE work; the response is source-code discipline,
not panic. The SW header openly documents paper/code differences, mode caveats,
and prior-table issues. That makes it a good precedent for how to discuss BGS
without premature accusations.

## M01/M02/M09: Technical Witnesses That Prevent Overclaiming

The CBL variant scripts are concrete evidence that H1/H2/H3 changed different
economic objects: direct `lambda_CBL`, `NU_CBL`, and lagged CBL cashflow. The
Appendix L D418 sensitivity table shows that private-loan scale and stabilizer
choices remain materially relevant even after finite mechanics. D63 logs are
the strongest posterior-overclaim warning: Dynare printed posterior-looking
tables after a 40-draw mechanics run, with a high acceptance ratio, while
warning about singular covariance and explicitly skipping posterior
computations.

## D446/D447: Tool And Regeneration Lessons

D446 Phase 04 is a future-tool blueprint: it gives fresh-student commands and
expected outputs for main-paper figures, tables, sampler diagnostics, active
lambda extraction, and OBC boundary certificates. D447 Phase 03 and the Codex
fallback review show the review side of that tool: code alignment can support
or downgrade claims, but it cannot prove correctness; Claude review must obey
external-disclosure boundaries; fallback review is evidence, not certification.

## V6 Implications

V6 should add narrative chapters or expanded sections on:

- the five-layer meaning of published-results replication;
- synthetic validation as DGP/observation/likelihood/recovery contract;
- branch-preserving reviews that failed to transfer into runtime lanes;
- pydsge as workflow reconstruction;
- OBC exactness as a target-class decision, not proof magic;
- D63 as the canonical "posterior-looking mechanics" cautionary scene;
- D446 as the concrete seed for a future one-command audit-and-replicate tool.

## Nonclaims

Batch 03 does not claim V6 readiness, total corpus absorption, exact BGS
replication, published graph/table replication, structural effect-size
validation, publication-grade synthetic recovery, posterior convergence,
upstream pydsge correctness, or committee acceptance.
