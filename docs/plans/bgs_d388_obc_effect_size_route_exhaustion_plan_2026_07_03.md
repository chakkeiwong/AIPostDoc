# BGS D388 OBC/Effect-Size Route Exhaustion Plan

Date: 2026-07-03 HKT

## Phase Objective

D388 continues the committee-submission goal after D387 without treating the
posterior-ridge report integration as overall completion. Its job is to decide
whether the OBC/effect-size blocker still has any genuinely new
package-local, source-backed route left after D303, D317, D338, D339, D340, and
D379, or whether the current committee report should carry a final
route-exhaustion certificate for this lane and move to Appendix I--L.

This is an evidence aggregation and route-classification phase. It does not
edit source YAML/data/model files, does not create new model claims, and does
not run new Dynare or pydsge simulations unless the audit first identifies a
new source-backed object that has not already been rejected.

## Entry Conditions

- D303 says no further local OBC tweak is justified.
- D317 says the independent Dynare/OccBin comparator is not constructible from
  current artifacts.
- D338 accepts the same-object initial-state and shock-unit contract.
- D339 rejects full-path h185 accepted approximation under that accepted
  contract.
- D340 integrates the D338/D339 OBC boundary into the report.
- D379 certifies the OBC/effect-size lane as blocked unless one of four
  explicit reopening routes appears.
- D387 closes only posterior-ridge report integration and leaves OBC/effect-size
  and Appendix I--L open.

## Evidence Contract

Question: after the D303--D340 and D379 evidence, is there a new
package-local, source-backed OBC/effect-size route that could legitimately
change the committee claim, or is the route exhausted under current evidence?

Baseline/comparator:

- D286 pydsge source-default active-lambda path;
- D338 same-object initial-state and shock-unit contract;
- D339 h101/h102/h185 approximation-error evidence;
- D303/D317/D379 route certificates;
- current D176 committee monograph text after D387.

Primary criterion:

- Reopen OBC only if a route is both source-backed and not already rejected by
  D303/D317/D338/D339/D379; otherwise certify
  `D388_OBC_EFFECT_SIZE_ROUTE_EXHAUSTED_CURRENT_EVIDENCE`.

Veto diagnostics:

- any proposed route is only a local tweak already ruled out by D303;
- any proposed route is an old current-artifact OccBin comparator already
  ruled not constructible by D317;
- any proposed route depends on h102 boundary-local agreement to claim h185
  full-path validity;
- any proposed route ignores the D338 accepted object contract;
- any proposed route promotes structural QE/CBL effect sizes while the h185
  exact-OBC/accepted-approximation gates fail.

Explanatory diagnostics:

- route matrix for D379's four reopening possibilities;
- table of D339 headline and gate evidence;
- report coverage check for the route-exhaustion language;
- next-blocker handoff.

Nonclaims:

- no final full-BGS replication;
- no exact OBC validation;
- no accepted full-path approximation;
- no structural QE/CBL effect-size validation;
- no paper-error accusation;
- no Appendix I--L same-object replication;
- no overall committee-submission completion.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D388 uses D338 accepted object contract and D339 full-path error evidence, not pre-D338 objections. |
| proxy metric promoted | PASS: h101/h102 agreement is treated as limited code evidence only; h185 gates control full-path claims. |
| missing stop condition | PASS: close either with a new source-backed route node or with route-exhaustion certificate and Appendix I--L handoff. |
| unfair comparison | PASS: D388 distinguishes prefix/boundary evidence from official 185-period policy path. |
| hidden assumption | PASS: D379's four reopening routes are explicit and each route receives a current-evidence status. |
| stale context | PASS: D387 and current report text are included so this phase cannot ignore the latest posterior/report state. |
| irrelevant artifact risk | PASS: output artifacts directly decide whether another OBC runtime is justified or whether to move to Appendix I--L. |

Audit verdict:

```text
D388_PLAN_AUDIT_PASS_ROUTE_CLASSIFICATION_NOT_RUNTIME
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Four reopening routes | D379 certificate | They are the current explicit OBC reopening criteria. | A fifth source-backed route could exist but be missed. | route matrix includes `unknown_new_public_source` as not found, not impossible. | reviewed baseline |
| No new runtime by default | D303/D317/D339 | Existing runtime evidence already rejects local tweaks and h185 promotion. | Could miss a new object if found. | reopen only when source-backed object exists. | reviewed stop condition |
| Current report as comparator | D387 PDF/text | Committee claim depends on reader-facing document. | Report may already say enough, making edits unnecessary. | phrase coverage check. | reviewed default |
| Appendix I--L handoff | active goal / D304-D377 | It is the next live scientific blocker if OBC is route-exhausted. | Could skip a viable OBC route. | route matrix must pass before handoff. | reviewed default |

## Commands

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python \
  docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d388_obc_effect_size_route_exhaustion_2026_07_03/run/d388_obc_effect_size_route_exhaustion.py
```

If and only if the report coverage check fails or the route-exhaustion language
is materially incomplete, patch the committee monograph and rebuild:

```bash
cd docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex
pdftotext -layout bgs_human_derivation_monograph_d176.pdf bgs_human_derivation_monograph_d176_pdf_text.txt
```

## Stop Conditions

- Stop this phase after route matrix, certificate, phase result, and senior-PI
  readout are written.
- If a new source-backed route exists, create a bounded D389 OBC route plan
  before runtime.
- If no new route exists, do not run more OBC diagnostics; hand off to Appendix
  I--L continuation.
- Do not mark the overall BGS committee-submission goal complete.
