# BGS D209 Accepted-Amplitude Known-Truth Protocol Plan

## Objective

Define a committee-grade accepted-amplitude known-truth validation protocol for
the current BGS reconstruction effort. D209 should close the D207 "declared
recovery criterion" row if the protocol is complete enough to govern a later
bounded runtime validation run. It must not claim that validation has been run.

## Skeptical Plan Audit

Audit verdict: pass for protocol definition and preflight only.

The main risk is to confuse a written protocol with validation evidence. D209
therefore separates protocol acceptance from execution. It states pass/fail
criteria, veto diagnostics, target objects, sample ladder, software parity
requirements, and nonclaims. It does not run posterior/MCMC and does not close
the synthetic committee blocker.

Material risks checked:

- wrong baseline: use D207 closure rows and D208 teardown result, not older
  pre-D198 recovery-pressure interpretations;
- proxy metric drift: likelihood parity remains a required diagnostic, but
  recovery is judged against declared known-truth targets and vetoes;
- missing stop condition: stop after protocol completeness audit;
- hidden assumption: a final candidate is still not selected, so the protocol
  can govern the limited B16 bridge but cannot certify the final BGS model;
- artifact mismatch: produce a protocol matrix that says what can be executed,
  what is blocked, and what remains nonclaim.

## Evidence Contract

Question: Is there now a sufficiently explicit accepted-amplitude known-truth
protocol to guide a later committee-grade validation run?

Baseline: D207 closure gate, where the recovery criterion was `PARTIAL` and
posterior/equivalent validation was `FAIL`.

Primary criterion:

- D209 may mark the recovery-criterion row as protocol-ready only if the
  protocol defines candidate scope, DGP, amplitude, measurement covariance,
  truth vector, sample ladder, target objects, pass/fail tolerances, required
  pydsge and Dynare diagnostics, veto conditions, artifact contract, and
  nonclaims.

Veto diagnostics:

- missing final-candidate caveat;
- missing fixed measurement-covariance contract;
- missing scale-consistent truth semantics;
- no target objects or tolerances;
- no cross-software requirement;
- no treatment of D208 Dynare dirty teardown;
- no explicit distinction between protocol readiness and validation closure.

Explanatory diagnostics:

- which protocol rows are complete, partial, or blocked;
- whether D209 can close the D207 recovery-criterion row;
- which rows remain runtime blockers.

Nonclaims:

- no posterior/MCMC validity;
- no final BGS truth;
- no committee submission readiness;
- no publication-grade synthetic recovery;
- no full-amplitude B16 DGP certification.

## Required Artifacts

- accepted-amplitude known-truth protocol memo;
- protocol completeness matrix TSV;
- result JSON;
- phase result and gap ledger;
- senior-PI readout and node card;
- master-program update;
- report refresh if the protocol materially improves reader-facing clarity.

## Stop Conditions

Stop after the protocol completeness audit. Do not launch posterior/MCMC in
D209. If the protocol is complete, the next phase may be a separate bounded
runtime validation plan.
