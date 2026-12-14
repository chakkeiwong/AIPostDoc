# OBC-DEEP-08 Packet: QE Gap Propagation Contract

Date: 2026-05-19
Operation id: `OP-083`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-OBC-QE-GAP-PROPAGATION-01`
Target chapter: OBC and QE policy semantics
Target class: `chapter_package`

## Operation Summary

This operation specifies the source contract for how the lower-bound gap `r-rn` propagates into the
QE feedback equations. It does not claim that the baseline calibration generates active QE feedback,
because the YAML baseline sets `phi_qeb=0` and `phi_qek=0`. It does claim that nonzero-feedback
hypothesis worlds must preserve the typed gap object.

## Source Witnesses

- YAML shadow-rate rule and QE feedback equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-141`.
- YAML constrained placeholder:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:143-144`.
- YAML lower-bound object:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:205`.
- YAML baseline feedback calibration:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:258-263`.
- Prior nonzero-world split:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/OBC_DEEP_05_qe_gap_baseline_and_nonzero_worlds.md`.

## Gap Propagation Object

Both bond-QE and capital-QE feedback equations include the same gap-difference object:

```text
((r - rn) - rho*(r(-1) - rn(-1)))/(1-rho).
```

For a generic feedback coefficient `phi`, the direct feedback multiplier has the source form:

```text
phi/(1-phi) * (1-rho_qe_1-rho_qe_2)
```

times the gap-difference object. Therefore any branch that globally substitutes `r=rn` before
classifying the OBC regime mechanically removes this feedback channel in nonzero `phi` worlds.

MathDevMCP certified only a normalized identity for the unscaled gap symbol:

```text
phi*((r-rn)-rho*(rlag-rnlag))
```

It did not certify the full rational coefficient form because the assumption parser failed on the
nonzero-denominator constraints. This is recorded as a proof-tool limitation, not as a rejection of
the source expression.

## World Consequences

| World | Status | Reason |
| --- | --- | --- |
| baseline zero-phi world | `admitted_baseline_mute` | `phi_qeb=0` and `phi_qek=0` in the local YAML calibration |
| nonzero bond-QE feedback world | `expanded` | requires typed preservation of `r-rn` in `eps_qe_b_GDP` |
| nonzero capital-QE feedback world | `expanded` | requires typed preservation of `r-rn` in `eps_qe_k_GDP` |
| global `r=rn` substitution before regime typing | `rejected_for_nonzero_worlds` | erases the source gap object |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| baseline calibration proves OBC gap is globally irrelevant | `rejected` |
| baseline calibration mutes direct QE gap feedback | `admitted` |
| nonzero QE feedback worlds require `r-rn` preservation | `admitted_as_source_contract` |
| full rational feedback coefficient proof | `blocked_by_tool_assumption_encoding` |

## Tool-Design Requirement Delta

The typed OBC inspector must expose downstream gap users as structured rows:

```text
gap_variable: r-rn
downstream_equation: eps_qe_b_GDP or eps_qe_k_GDP
feedback_coefficient: phi_qe/(1-phi_qe)*(1-rho_qe1-rho_qe2)/(1-rho)
baseline_phi_status: zero or nonzero
claim_limit: baseline_mute or nonzero_world_active
```

## Chapter Readiness Delta

OBC/QE readiness improves to:

```text
qe_gap_propagation_contract_specified_for_nonzero_feedback_worlds
```

This adds chapter substance by separating the baseline calibration statement from the structural
policy-counterfactual requirement.
