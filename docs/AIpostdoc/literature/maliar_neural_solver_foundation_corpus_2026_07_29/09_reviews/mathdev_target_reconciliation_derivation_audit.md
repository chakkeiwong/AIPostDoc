# Derivation Gap/Proposal Report

Question: Determine whether the active neural future exponent with + sigma_c*sigma_a*epsilon_a is algebraically equal to the canonical future exponent after substituting a_prime = rho_a*a + sigma_a*epsilon_a.

Status: `proposal_ready`

## Coverage

- Targets inspected: 1
- Gaps: 1
- Proposals: 1
- Certifying proposals: 1

## Backend Route Plans

### (-sigma_c*y_prime + sigma_c*sigma_a*epsilon_a - pi_prime) = (-sigma_c*y_prime - pi_prime)

- Target label: ``
- Location: ` > line unknown`
- Selected route: `sympy:symbolic_identity` with status `ready_to_attempt`
- Boundary: Route planning is diagnostic only. A route candidate is not a proof, refutation, or validated derivation unless a scoped backend certificate or concrete counterexample is recorded by a downstream tool.

| Backend | Route | Status | Tool | Evidence Contract | Reason |
| --- | --- | --- | --- | --- | --- |
| `sympy` | `symbolic_identity` | `ready_to_attempt` | `derive_or_refute` | `derive_or_refute_result` | The lhs/rhs are inside the conservative scalar grammar for SymPy. |
| `bounded_counterexample` | `counterexample_search` | `ready_to_attempt` | `find_counterexample` | `counterexample_search_result` | A bounded finite-domain or fixed matrix counterexample search can be attempted. |
| `sage` | `matrix_domain_symbolic` | `not_applicable` | `derive_or_refute` | `derive_or_refute_result` | No matrix/domain notation was detected for a Sage-oriented route. |
| `lean` | `formal_proof` | `available` | `lean_check` | `lean_check_result` | Lean is available for explicit Lean source. |

## Tool Uses

| Tool | Purpose | Status | Output | Arguments |
| --- | --- | --- | --- | --- |
| `plan_backend_routes` | Plan deterministic backend routes for the direct target without claiming proof. | `planned` | `backend_route_plan_result` | `{'target': '(-sigma_c*y_prime + sigma_c*sigma_a*epsilon_a - pi_prime) = (-sigma_c*y_prime - pi_prime)'}` |
| `derive_or_refute` | Run deterministic proof/refutation routing and bounded counterexample search for the scoped derivation target. | `completed` | `derive_or_refute_result` | `{'target': '(-sigma_c*y_prime + sigma_c*sigma_a*epsilon_a - pi_prime) = (-sigma_c*y_prime - pi_prime)', 'givens': ['a_prime = rho_a*a + sigma_a*epsilon_a'], 'assumptions': ['sigma_c, sigma_a, epsilon_a are finite real numbers', 'y_prime and pi_prime are evaluated at a_prime'], 'backend': 'sympy'}` |
| `build_derivation_gaps` | Convert low-level derivation evidence into named gap records with proof/refutation boundaries. | `completed` | `derivation_gap_list` | `{'target': '(-sigma_c*y_prime + sigma_c*sigma_a*epsilon_a - pi_prime) = (-sigma_c*y_prime - pi_prime)'}` |
| `build_derivation_proposals` | Create concrete derivation proposals linked to each gap. | `completed` | `derivation_proposal_list` | `{'gap_count': 'derived'}` |

## Gaps And Proposals

### Can I derive (-sigma_c*y_prime + sigma_c*sigma_a*epsilon_a - pi_prime) = (-sigma_c*y_prime - pi_prime) from the supplied givens?

- Proposal: `derivation_proposal_derivation_gap_direct_target_refuted_1`
  - Location: `(-sigma_c*y_prime + sigma_c*sigma_a*epsilon_a - pi_prime) = (-sigma_c*y_prime - pi_prime)`
  - Problem: The scoped derivation obligation is refuted by a concrete counterexample artifact.
  - Why: The counterexample gives assignments for which lhs and rhs evaluate to different values.
  - Proposed fix: Accept the attached counterexample as a refutation of the scoped equality, then revise the source claim or assumptions.
  - Validation: `refuted_by_counterexample`; The proposal is backed by a concrete counterexample artifact.; Only certifying backend attempts or concrete counterexample artifacts can close a scoped derivation obligation. Diagnostic routes, missing assumption proposals, and formalization plans are not proof certificates.
  - Evidence refs: `derive_or_refute_result`, `route:symbolic`, `backend_attempt:sympy:unknown`, `backend_evidence:backend_unknown`, `backend_attempt:sympy_finite_domain:refuted`, `counterexample_search:refuted`

  - Derivation route:
    - Inspect counterexample: Use the attached assignments and lhs/rhs values to show the equality fails.
    - Revise target or assumptions: Either weaken the claim, add assumptions that exclude the counterexample, or replace the false equality.

  - Backend plan:
    - accept_counterexample: Use the concrete counterexample artifact as the scoped refutation artifact. Expected artifact: `counterexample`.

## Non-Claims

- `derivation_audit_report_not_applied_or_certified`: The derivation audit report is diagnostic guidance only; it does not apply edits, prove full-document correctness, or certify proposed repairs unless a scoped backend certificate or concrete counterexample is explicitly recorded.
- `general_theorem_proving_not_claimed`: This scoped workflow result does not claim general theorem-proving ability.
- `givens_not_formal_assumptions`: givens not formal assumptions
- `release_readiness_not_claimed`: This scoped workflow result does not claim release readiness.
