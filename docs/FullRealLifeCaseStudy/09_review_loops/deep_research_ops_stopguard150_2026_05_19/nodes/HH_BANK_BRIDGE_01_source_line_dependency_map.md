# HH-BANK-BRIDGE-01 Packet: Source-Line Dependency Map

Date: 2026-05-19
Operation id: `OP-091`
Primary node: `HH-BANK-BRIDGE-01`
Selected node: `CH-HH-BANK-SOURCE-LINE-DEPENDENCY-01`
Target chapters: Household block; banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation builds a source-line dependency map linking household deposit-rate definitions,
household MRS normalization, and banking C.75 SDF sign adjudication. It does not settle the final
C.75 sign. It makes explicit which source lines must be read together before a paper-sign or typo
claim is allowed.

## Source Witnesses

- Paper C.53 deposit-rate definition:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2238-2239`.
- Paper C.57 rendered household MRS normalization:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2258`.
- Paper C.74 and C.75 banking SDF neighborhood:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2353-2362`.
- YAML household and banking equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:29-35,63-66`.

## Dependency Map

| Source object | Local role | Downstream dependency |
| --- | --- | --- |
| C.53 `r^d_t = rr_t + v_{u,t}` | deposit-rate object entering household Euler and banking equations | fixes the sign convention of `rd` relative to the real return wedge |
| C.57 rendered `h*gamma` fraction | household MRS normalization fork | affects the marginal-utility/SDF object used in household bridge |
| C.74 `nu_n` equation with `r^d_t` | net-worth shadow value relation | links deposit return to banker value recursion |
| C.75 statement about `Lambda_t/Lambda_{t-1} R^d_t = 1` | SDF ratio identity | determines whether deposit-return contribution is plus or minus under a chosen ratio |
| YAML `omeg*OM = -rd(-1)*OM + ...` | implemented minus branch | matches local SDF-ratio logic but not rendered C.75 plus sign |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| C.75 sign can be judged from the displayed C.75 line alone | `rejected` |
| C.75 sign requires C.53/C.74/SDF-ratio source neighborhood | `admitted` |
| C.57 normalization is independent of SDF convention | `rejected_as_unproven` |
| final C.75 typo claim | `blocked_pending_source_generation_or_convention_evidence` |

## Chapter Readiness Delta

Household/banking bridge readiness improves to:

```text
source_line_dependency_map_for_household_sdf_and_banking_c75
```

The bridge chapter can now cite the exact source neighborhoods that jointly govern the sign branch.
