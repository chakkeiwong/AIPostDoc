# BGS D206 Accepted-Amplitude Synthetic Validation Protocol Plan

## Objective

Use the D182-D198 synthetic evidence to decide whether the BGS committee report
has a defensible accepted-amplitude synthetic-validation lane, and define the
exact evidence required to close or fail that lane later.

## Skeptical Plan Audit

Audit verdict: pass for a bounded synthesis/decision packet.

This plan must not rerun broad posterior sampling, create a new final model,
or promote the D198 low-amplitude result to committee validation. The current
evidence says scale `0.15` is the only tested amplitude with finite no-flag
synthetic paths in the package-local simulator, while scale `0.2` and larger
attempts fail under the current route. D198 also says that once the declared
truth uses the same `0.15` shock scale as the generated residuals, the
scale-consistent truth dominates the previous recovery points and Dynare
agrees tightly on the selected likelihood objects.

Material risks checked:

- wrong baseline: use D182 amplitude attempts and D198 scale-consistent truth
  repair, not the older misdeclared D196-D197 interpretation;
- proxy metric drift: likelihood parity is code-bridge evidence, not posterior
  recovery or final truth;
- missing stop condition: stop at a protocol decision; do not launch MCMC or
  a larger simulator ladder in D206;
- hidden assumption: an accepted-amplitude lane is not automatically valid
  merely because full amplitude crashes;
- artifact mismatch: generate a TSV/JSON decision matrix from existing
  evidence, not a prose-only claim.

## Evidence Contract

Question: Can the current synthetic evidence justify an accepted-amplitude
validation protocol frontier, and what exact evidence would be needed before
the committee report could call the synthetic blocker closed?

Baseline: D203 verdict
`D203_SYNTHETIC_LOW_AMPLITUDE_CODE_BRIDGE_PASS_BUT_COMMITTEE_VALIDATION_OPEN`.

Primary criterion:

- D206 may nominate an accepted-amplitude lane only if the evidence shows a
  unique highest accepted amplitude, cross-implementation same-object parity,
  and scale-consistent truth dominance over the previous recovery points.

Veto diagnostics:

- no accepted finite/no-flag amplitude found;
- pydsge-Dynare parity fails on selected synthetic points;
- scale-consistent truth does not dominate the previous D196/D197 recovery
  points;
- script cannot resolve the required D182, D198, or D203 evidence.

Explanatory diagnostics:

- accepted/rejected scale counts;
- worst pydsge-Dynare selected-point likelihood residual;
- scale-consistent truth gain per observation;
- specific closure evidence still missing.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior or MCMC validity;
- no final BGS truth;
- no committee readiness;
- no claim that scale `0.15` represents the full-amplitude B16 DGP.

## Required Artifacts

- generated D206 decision JSON;
- generated D206 decision matrix TSV;
- D206 protocol memo;
- D206 phase result and gap-ledger update;
- master-program update;
- monograph refresh only if D206 changes reader-facing claims.
