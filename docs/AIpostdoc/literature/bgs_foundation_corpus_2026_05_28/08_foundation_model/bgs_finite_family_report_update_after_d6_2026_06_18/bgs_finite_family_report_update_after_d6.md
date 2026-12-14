# BGS Reconstruction After D6: Finite Family, Not A Final Model

Date: 2026-06-18

## Plain-English Bottom Line

We still do not have "the" final BGS model.

What changed after the new D5/D6 work is more precise. The finite family result is stronger than it
was on June 14: the leading candidate passed its own diagnostic layer, and then all eight finite
candidates passed the same diagnostic layer. That means the family is not just a paper exercise. It
is a small family with executable diagnostic evidence.

But the same evidence also tells us something uncomfortable: the basic runtime diagnostics do not
choose the model. They do not eliminate any of the eight finite candidates. So the honest result is
still simple: BGS is currently reconstructed as a finite family of eight candidates, with one
planning lead. It is not reconstructed as a unique final model.

The planning lead remains:

```text
cand_l64a_l68a_eq8a
```

In human terms, that is the candidate that uses the currently strongest reading of the line-64
banker discount-factor row, the new-bankers asset-base row, and the capital-law row. It is the best
first target for a later debug ladder, not a proof that we have recovered the published BGS model.

## What D5 And D6 Changed

The June 14 report already said we had a finite family rather than one model. Since then, we ran
two stronger diagnostic steps.

First, the planning lead passed its own diagnostic layer. Its parser run, residual check, steady
output, Blanchard-Kahn check, and model diagnostics all reached the expected diagnostic outcome
under the current contract.

Second, the same style of diagnostic was rerun across all eight finite candidates. Seven passed
directly. The planning lead had one packaging or cache crash on the first D6 run, then passed in a
clean retry directory with the same model file hash. In the accepted D6 runs, all eight candidates
had:

- parser pre/post exits equal to zero;
- Dynare exit equal to zero;
- zero printed tagged residuals;
- steady output present;
- 12 unstable eigenvalues for 12 forward-looking variables;
- verified rank condition;
- no obvious `model_diagnostics` problem.

This is real progress, but it is not the progress of finding a singleton. It is the progress of
learning that the finite family survives the basic diagnostics together.

## What D5 And D6 Did Not Change

D5 and D6 did not resolve the source ambiguities.

The central line-64 issue is still not settled. The code and Euler reading remains the best
planning branch, but the printed C.75 source record still leaves a positive sign or layout/timing
ambiguity. That is why `L64-B` remains live and why `L64-C` remains a source boundary item rather
than an executable ninth candidate.

The line-68 issue is also still live. The source-static reading favors new bankers entering with
bank-held capital and bonds. The YAML/code witness still uses total capital and bonds. That
alternative might be an implementation convention, a generated-code transformation, or a real
target difference. D6 does not adjudicate it.

The capital-law issue is still live as a comparator. BGS source/YAML favor the factor branch, while
the Smets-Wouters/Pfeifer executable macro-backbone comparator omits the factor. That does not mean
the predecessor code is wrong. It means the normalization difference must remain visible.

Most importantly, the OBC/ZLB, CBL, QE, observable, flex output gap, helper row, and parafunc
obligations are not validated by parser/steady/check diagnostics. They still block final runtime,
simulation, estimation, empirical, and executable-readiness claims.

## The Eight Candidates In Human Terms

The family comes from three unresolved binary choices.

Choice 1: line 64, the banker discount-factor row.

- Version A uses the code and Euler coherent negative lagged deposit rate reading. This is the
  planning branch.
- Version B preserves the printed/source-stress alternative.
- Version C is not an executable candidate. It is the unresolved source boundary around the C.75
  timing/sign identity.

Choice 2: line 68, the new-bankers asset base.

- Version A uses bank-held capital and bonds. This is favored by the source-static reading.
- Version B uses total capital and bonds. This remains a YAML/code comparator.

Choice 3: the capital law.

- Version A uses the BGS source/YAML investment-shock factor. This is target favored.
- Version B keeps the Smets-Wouters/Pfeifer no-factor executable comparator.

Combining the A/B choices gives eight finite executable candidates. D6 says all eight survive the
current basic diagnostic ladder. It does not say all eight are equally plausible, and it does not
say one is true.

## Why The Planning Lead Still Leads

The planning lead still leads for source and economic reasons:

- line 64: the code and Euler branch is coherent with lagged deposit repayment timing, adjacent bank
  rows, and the public YAML witness, but it is not source-certified;
- line 68: the bank-held asset-base branch respects the holder-specific structure of a model with
  household, bank, and central-bank/QE holdings;
- capital law: the BGS source/YAML factor branch is the best target model reading, while the
  Smets-Wouters/Pfeifer no-factor row remains a normalization comparator.

The post-D6 discrimination package therefore reaffirms `cand_l64a_l68a_eq8a` as the planning lead.
It also reaffirms that the other seven candidates should remain in the report and in any fallback
debug policy.

That post-D6 review also checked branch-stress and dynamic-signature evidence. Those diagnostics
were useful as warning and localization evidence, but they did not veto any finite candidate or
change the source and economic ranking.

## What A Senior PI Should Decide Now

There are two reasonable decisions.

Decision 1: accept the finite-family report as the honest current BGS reconstruction endpoint.

That means the project says plainly: we have narrowed BGS to a defensible finite family and a best
debugging target, but the paper/code/source record does not support a unique final model yet.

Decision 2: authorize a targeted debug ladder for the planning lead.

That debug ladder should start with `cand_l64a_l68a_eq8a`, but it must carry the seven retained
comparators as fallback branches. It must also state in advance what would count as success or
failure for line 64, line 68, the capital law, CBL, OBC/ZLB, QE measurement, observables, and
runtime diagnostics.

What we should not do next is another generic D6 style rerun. D6 already showed that the simple
diagnostic layer does not prune the family.

## Audit Appendix: Candidate Labels

The eight finite executable candidates are:

- `cand_l64a_l68a_eq8a`: L64-A / L68-A / EQ8-A. This is the planning lead.
- `cand_l64a_l68a_eq8b`: L64-A / L68-A / EQ8-B. This keeps the predecessor capital-law comparator.
- `cand_l64a_l68b_eq8a`: L64-A / L68-B / EQ8-A. This keeps the YAML total-asset balance-sheet
  comparator.
- `cand_l64b_l68a_eq8a`: L64-B / L68-A / EQ8-A. This keeps the printed line-64 stress branch.
- `cand_l64a_l68b_eq8b`: L64-A / L68-B / EQ8-B. This keeps two comparator choices.
- `cand_l64b_l68a_eq8b`: L64-B / L68-A / EQ8-B. This keeps two comparator choices.
- `cand_l64b_l68b_eq8a`: L64-B / L68-B / EQ8-A. This keeps two comparator choices.
- `cand_l64b_l68b_eq8b`: L64-B / L68-B / EQ8-B. This keeps all comparator choices.

`L64-C` is not listed as a ninth executable candidate. It remains a source boundary item because
the line-64 timing/sign ambiguity has not been reduced to a precise third equation.

## Audit Appendix: What Would Be Needed For A Singleton Claim

A future report could claim a single corrected BGS model only after stronger evidence settles:

1. line 64, either by source, erratum, author-code/source-generation evidence, or a decisive
   derivation/debug contract;
2. line 68, including whether the YAML total-asset row is convention, transformation, or target
   difference;
3. the capital-law normalization relative to BGS and the Smets-Wouters/Pfeifer predecessor;
4. the CBL level/GDP-ratio convention;
5. the OBC/ZLB implementation method;
6. the QE observable and measurement contract;
7. a later validation ladder with promotion and veto criteria stated before running.

Until then, the honest result is finite-family non-identifiability with a planning-leading debug
target.

## Non-Claims

This report does not claim:

```text
final debugged BGS model
singleton corrected BGS model
branch truth
BGS correctness
OBC/ZLB validation
simulation validity
estimation validity
empirical replication
executable readiness
runtime readiness
thesis progress
product capability
funding readiness
unsupervised autonomy
```
