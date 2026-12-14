# BGS D229 OBC Approximation-Error Bound Infeasibility Packet Plan

Date: 2026-06-30

## Objective

Turn D217's rejected accepted-approximation-standard verdict into a
committee-readable approximation-error-bound infeasibility packet. D229 does
not run new simulations. It reads the saved D199-D202/D217 evidence and asks
whether the existing flagged official-mask counterfactual evidence contains
enough quantitative materiality information to bound approximation error for
headline QE/CBL effect sizes.

## Evidence Contract

Question:

Can the current official-mask BGS counterfactual evidence provide a defensible
quantitative approximation-error bound for committee submission, or must the
OBC, official effect-size, and independent-regeneration blockers remain open?

Baseline/comparator:

- D199 independent quantity regeneration and OBC flag ledger;
- D200 effect-extrema/OBC veto overlap;
- D201 headline-extrema neighborhood localizer;
- D202 committee OBC boundary decision;
- D217 accepted approximation standard gate.

Primary pass/fail criterion:

- Pass only if existing artifacts provide a quantitative approximation-error
  bound that separates headline effect sizes from exact-OBC failure
  neighborhoods and explains why flagged paths are harmless for the claims.
- Fail with useful evidence if the saved tables instead show flags are
  materially located on the headline extrema and no bound exists.

Veto diagnostics:

- every official masked path is flagged;
- selected headline dates directly overlap or sit within one quarter of
  no-exact-candidate failure dates;
- D217 rejects accepted approximation promotion;
- no saved exact comparator, no forced-regime error bound, and no numerical
  bound on headline approximation error.

Explanatory diagnostics:

- path-level flag coverage;
- headline target direct and one-quarter overlap shares;
- summary of available regenerated headline quantities;
- exact missing rows needed for a future pass.

Nonclaims:

- no final structural counterfactual replication;
- no paper-error claim;
- no final BGS truth;
- no posterior claim;
- no source YAML/data/model edits;
- no new runtime evidence.

## Skeptical Plan Audit

Wrong-baseline risk: D229 must not treat stored author output or D199 finite
arrays as exact structural validation. It uses D199-D217 as evidence about
whether a bound exists, not as proof the approximation is valid.

Proxy-metric risk: a large number of saved tables does not make an
approximation standard. The packet must state whether a quantitative bound is
actually present.

Artifact-answer risk: D229 must produce a committee-readable missing-bound
certificate and next-node list, not another list of file paths.

Audit verdict:

`PASS_FOR_NO_NEW_RUNTIME_APPROXIMATION_BOUND_INFEASIBILITY_PACKET`.

## Command

```bash
python3 docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d229_obc_approximation_error_bound_infeasibility_packet_2026_06_30/run/d229_obc_approximation_error_bound_infeasibility_packet.py
```

## Closure Rule

Close as one of:

- `D229_APPROXIMATION_ERROR_BOUND_ABSENT_BLOCKERS_REMAIN_OPEN`;
- `D229_APPROXIMATION_ERROR_BOUND_PRESENT_WITH_LIMITS`;
- `D229_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT`.
