# BANK-DEEP-12 Packet: C.77 Special-Case Restriction Certificate

Date: 2026-05-19
Operation id: `OP-073`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C77-SPECIAL-CASE-RESTRICTION-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation gives the YAML aggregate C.77 world its fairest surviving interpretation: it can be
equivalent to the rendered paper bank-held C.77 only under explicit household/bank/QE residual
restrictions. Earlier packets proved the generic residual. This packet records the exact
restrictions that would make the residual vanish.

It does not admit the YAML aggregate world as generally correct. It converts a vague "special case"
into a testable branch.

## Source Witnesses

- C.77 rendered/YAML split:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_06_c77_rendered_source_runtime_split.md`.
- C.77 residual proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_02_c77_branch_pruning_packet.md`.
- YAML market clearing:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:76-77`.

## Restriction System

The generic C.77 residual is:

```text
omega/gamma * [
  KB_Y*(KH/K*kh + (KB/K - 1)*kb + eps_qe_k)
  + QB*BB_Y*(BH/B*bh + (BB/B - 1)*bb + eps_qe_b)
].
```

A sufficient special-case restriction is:

```text
eps_qe_k = -KH/K*kh - (KB/K - 1)*kb,
eps_qe_b = -BH/B*bh - (BB/B - 1)*bb.
```

MathDevMCP certified that substituting these restrictions into the residual gives zero.

Backend: `sympy`.
Status: `equivalent`.

## Interpretation

The restrictions are strong. They tie QE wedges exactly to household and bank deviations. They are
not generic market-clearing identities, and they are not currently evidenced by the paper or YAML
runtime semantics. Therefore:

- the YAML aggregate C.77 branch is not a generic alias;
- the special-case alias world survives only as an explicit closure-restriction world;
- active QE or household/bank balance-sheet deviations generally break the alias.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| YAML aggregate C.77 is generically equivalent to paper bank-held C.77 | `rejected` |
| YAML aggregate C.77 can be equivalent under explicit restrictions | `admitted_as_special_case_world` |
| special-case restrictions are already source-evidenced | `rejected_current_evidence` |
| next test | `runtime/source_generation_or_QE_closure_evidence` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C77_special_case_alias_restrictions_certified_but_not_source_admitted
```

The chapter can now treat the YAML aggregate world as a precise hypothesis rather than a vague
shortcut or immediate bug.
