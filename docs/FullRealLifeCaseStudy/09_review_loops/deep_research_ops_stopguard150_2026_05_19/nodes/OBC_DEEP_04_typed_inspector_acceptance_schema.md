# OBC-DEEP-04 Packet: Typed OBC Inspector Acceptance Schema

Date: 2026-05-19
Operation id: `OP-044`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-OBC-TYPED-INSPECTOR-01`
Target chapter: OBC and diagnostic implementation semantics
Target class: `mod_candidate_promotion`

## Operation Summary

This operation converts the OBC runtime blocker into a concrete typed-inspector acceptance schema.
It uses the YAML constrained-variable declaration, the placeholder constraint, the lower-bound
object, the downstream QE feedback equations, and the existing OBC fixture reports. It does not run
pydsge and does not claim runtime validation.

## Source Witnesses

- YAML constrained variable:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:10`.
- YAML policy/QE/OBC source:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-144,205`.
- OBC runtime semantics packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_OBC_DEEP_02_obc_runtime_packet.md`.
- Product-zero counterexample:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/OBC_DEEP_03_product_zero_counterexample_packet.md`.
- OBC fixture report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/branch_report.md`.

## Typed Inspector Schema

```text
obc_contract_id:
constrained_variable: r
shadow_rate_variable: rn
lower_bound_object: x_bar
source_placeholder_equation: r = rn
semantic_target: r = max(x_bar, rn)
product_zero_candidate: (r - x_bar)*(r - rn) = 0
required_inequalities:
  - r >= x_bar
  - r >= rn
  - if r = x_bar then x_bar >= rn
  - if r = rn then rn >= x_bar
downstream_gap_users:
  - eps_qe_b_GDP equation uses r-rn
  - eps_qe_k_GDP equation uses r-rn
runtime_validation_status: blocked
diagnostic_claim_limit: static semantic contract only
```

## Fixture Promotion Law

| Fixture world | Inspector decision |
| --- | --- |
| source placeholder `r=rn` | preserve as pydsge-style source witness, reject as ordinary global equality |
| product-zero equality | admit arithmetic diagnostic, require inequalities before promotion |
| literal max | admit semantic target, fail closed if parser/runtime cannot support it |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| OBC blocker is only "runtime unavailable" | `refined` |
| typed OBC inspector acceptance schema | `specified` |
| product-zero fixture can promote without inequalities | `rejected` |
| nonzero QE feedback worlds require preserving `r-rn` gap | `admitted_structural_requirement` |
| OBC runtime readiness | `blocked` |

## Tool-Design Requirement

Owner MCP: `DynareMCP` with MathDevMCP proof assistance.

Capability needed: `typed_obc_runtime_inspector`.

Acceptance test: given the BGS YAML and the three OBC fixtures, the inspector must emit the schema
above, classify `r-rn` downstream uses, generate product-zero wrong-branch counterexamples when
inequalities are absent, and refuse `OBC_runtime=pass` without a trusted runtime trace.

## Chapter Readiness Delta

OBC readiness improves from:

```text
typed_contract_admitted_with_product_zero_counterexample_and_inequality_gate
```

to:

```text
typed_obc_inspector_acceptance_schema_specified_runtime_blocked
```

This turns the OBC blocker into an executable MCP requirement with a concrete acceptance test.

