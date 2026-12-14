# Committee OBC Approximation-Error Bound Infeasibility Packet

Verdict: `D229_APPROXIMATION_ERROR_BOUND_ABSENT_BLOCKERS_REMAIN_OPEN`

Existing OBC/counterfactual artifacts do not contain a defensible approximation-error bound. All official masked D199 paths are flagged, D200-D201 place headline extrema on or within one quarter of OBC no-exact-candidate neighborhoods, and D217 rejects approximation-standard promotion.

The point is not that the regenerated quantities are useless. The point is that they are not yet structurally interpretable as headline QE/CBL effect sizes. The current evidence places the headline dates on the lower-bound failure neighborhood and supplies no numerical bound showing that the fallback approximation error is harmless.

## Quantitative Materiality

- Official masked D199 paths flagged: `16/16`.
- Aggregate selected headline dates within one quarter of the failure neighborhood: `3/3`.
- Draw-level selected headline dates within one quarter of the failure neighborhood: `12/12`.
- D217 verdict: `D217_ACCEPTED_APPROXIMATION_STANDARD_REJECTED_EFFECT_SIZE_BLOCKERS_OPEN`.

## Regenerated Quantity Context

- `ALL_independent_state_sim0_minus_sim4` target `c`: mean max `0.950604447769404` at `2013-07-01 00:00:00`, mean min `-8.400671480260264` at `2008-07-01 00:00:00`.
- `ALL_independent_state_sim0_minus_sim4` target `i`: mean max `6.362331396414717` at `2010-07-01 00:00:00`, mean min `-24.947047381231044` at `2008-07-01 00:00:00`.
- `ALL_independent_obs_oim0_minus_oim4` target `Infl`: mean max `1.5945740948569966` at `2010-07-01 00:00:00`, mean min `-19.805456800637927` at `2008-07-01 00:00:00`.

## Missing Rows For Future Acceptance

- `accepted_exact_obc_comparator`: separates true lower-bound regime path from fallback approximate path.
- `quantitative_error_bound_for_headline_effects`: shows flagged-path approximation error is small relative to reported QE/CBL effects.
- `date_local_error_bound_at_headline_extrema`: headline extrema are on or near no-exact-candidate dates.
- `cross_solver_exact_or_accepted_comparator`: prevents pydsge fallback flags from being treated as an oracle.
