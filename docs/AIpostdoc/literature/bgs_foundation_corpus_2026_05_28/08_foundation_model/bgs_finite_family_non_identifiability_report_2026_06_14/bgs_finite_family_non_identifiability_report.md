# BGS Reconstruction: What We Know Now

Date: 2026-06-14

## Plain-English Bottom Line

We do not yet have "the" BGS model.

What we have is more modest, but useful: the paper, the public code witness, and the closest
predecessor models narrow the reconstruction to a small family of eight plausible model versions.
One version is the best starting point for further debugging, but the evidence does not justify
declaring it the unique corrected BGS model.

The best current practical summary is:

```text
BGS is reconstructed as a finite family of eight candidates, not as one final model.
```

The best current starting point for any future debugging is:

```text
cand_l64a_l68a_eq8a
```

That name is only an audit label. In human terms, it means the version that follows the strongest
current reading of the line-64 equation, the new-bankers balance-sheet equation, and the capital-law
equation.

## Why A Single Model Cannot Be Claimed Yet

The obstacle is not that the computer failed to run a model. The obstacle is that the source record
does not identify one model.

The BGS paper is not a clean textbook specification. It contains typographical hazards, omitted
implementation choices, and places where the paper and code witnesses do not fully agree. If we
pick one version too early, we risk spending weeks debugging our own guess rather than debugging
the BGS model.

The main unresolved issue is line 64. The public code/YAML witness supports one sign and timing
choice, while the printed source record leaves a conflicting or ambiguous reading. That conflict is
strong enough that a final singleton claim would be premature.

There are also practical implementation boundaries that a real runtime replication would still
need to settle:

- how the CBL convention is represented in executable units;
- how the occasionally binding constraint and zero lower bound should be implemented;
- how QE observables should be measured;
- how much authority the YAML witness should have when it conflicts with printed or predecessor
  structure.

Those are not cosmetic details. They affect whether a future model file is a faithful BGS
replication or merely a convenient runnable object.

## The Eight Candidates In Human Terms

The eight candidates come from three unresolved yes-or-no choices.

Choice 1: line 64.

- Version A follows the public code/Euler-style reading with a negative lagged deposit-rate term.
- Version B preserves the printed/source-stress alternative.
- A broader possible Version C remains only a source-boundary issue, because it has not yet been
  reduced to one precise executable equation.

Choice 2: the new-bankers balance-sheet equation.

- Version A uses bank-held capital and bonds, which is favored by the source-static reading.
- Version B uses total capital and bonds, which remains a real code witness.

Choice 3: the capital law.

- Version A follows the BGS source/YAML factor branch.
- Version B keeps the Smets-Wouters/Pfeifer no-factor predecessor comparator.

Combining the A/B choices gives eight executable candidates. All eight survived the first Dynare
classification ladder, so none can be honestly deleted yet.

## What The First Runtime Evidence Actually Says

The first executable ladder was deliberately limited. It checked whether the eight candidate model
files could pass basic Dynare steps:

```text
parser -> resid(1) -> steady -> check -> model_diagnostics
```

All eight passed that first ladder. They had zero static residuals at the mechanical zero baseline,
a steady output, a verified rank condition, and no obvious `model_diagnostics` problem.

This matters because the candidate family is not just prose. It has reached a basic executable
classification stage.

But this does not prove the candidates are correct. The ladder was not a simulation, not an
estimation, not an empirical replication, and not a full validation of the BGS occasionally binding
constraint, zero-lower-bound, or QE environment.

The branch-stress probes also show that the choices matter. Changing the line-64 branch, the
new-bankers balance-sheet branch, or the capital-law branch changes residual signatures under
off-baseline probes. So the family is not just eight names for the same model.

## Why The Leading Candidate Leads

The leading candidate is the one that uses the strongest current branch in each of the three
choice points:

- line 64: the public code/Euler-supported branch;
- new-bankers balance sheet: the source-static bank-held capital and bonds branch;
- capital law: the BGS source/YAML factor branch.

That is why `cand_l64a_l68a_eq8a` is the right first debugging target.

It is not a truth certificate. It is a disciplined starting point. The retained alternatives remain
important because they show where to branch if the leading candidate fails stronger source,
convention, or runtime diagnostics.

## What A Senior PI Should Decide

There are two reasonable decisions.

Decision 1: accept this as the current honest BGS reconstruction endpoint.

That means we stop claiming there is a single recovered BGS model and instead report the finite
candidate family, the leading debugging candidate, and the unresolved blockers.

Decision 2: authorize a separate debug contract for the leading candidate.

That contract should start with `cand_l64a_l68a_eq8a`, keep the other seven candidates as fallbacks,
and state in advance what would count as success or failure for line 64, CBL, OBC/ZLB, QE
measurement, and runtime diagnostics.

What we should not do is restart a broad candidate search or pretend the leading candidate is
already the final BGS model.

## Audit Appendix: Candidate Labels

Internal status label:

```text
HONEST_NON_IDENTIFIABILITY_REPORT_WITH_FINITE_CANDIDATE_FAMILY
```

The eight executable candidates are:

- `cand_l64a_l68a_eq8a`: L64-A / L68-A / EQ8-A. This is the planning-leading candidate.
- `cand_l64a_l68a_eq8b`: L64-A / L68-A / EQ8-B. This keeps the predecessor capital-law comparator.
- `cand_l64a_l68b_eq8a`: L64-A / L68-B / EQ8-A. This keeps the YAML total-asset balance-sheet
  comparator.
- `cand_l64b_l68a_eq8a`: L64-B / L68-A / EQ8-A. This keeps the printed line-64 stress branch.
- `cand_l64a_l68b_eq8b`: L64-A / L68-B / EQ8-B. This keeps two comparator choices.
- `cand_l64b_l68a_eq8b`: L64-B / L68-A / EQ8-B. This keeps two comparator choices.
- `cand_l64b_l68b_eq8a`: L64-B / L68-B / EQ8-A. This keeps two comparator choices.
- `cand_l64b_l68b_eq8b`: L64-B / L68-B / EQ8-B. This keeps all comparator choices.

`L64-C` is not listed as a ninth executable candidate. It remains a source-boundary item because
the line-64 timing/sign ambiguity has not been reduced to a precise third equation.

## Audit Appendix: What Would Be Needed For A Singleton Claim

A future report could claim a single corrected BGS model only after stronger evidence settles:

1. line 64, either by source, erratum, or derivation;
2. the CBL level/GDP-ratio convention;
3. the OBC/ZLB implementation method;
4. the QE observable and measurement contract;
5. a debugging and validation ladder for the leading candidate with promotion and veto criteria
   stated before running.

Until then, the honest result is finite-family non-identifiability.

## Non-Claims

This report does not claim:

```text
final debugged BGS model
singleton corrected BGS model
branch truth
BGS correctness
simulation validity
empirical replication
executable readiness
runtime readiness
thesis progress
product capability
funding readiness
unsupervised autonomy
```
