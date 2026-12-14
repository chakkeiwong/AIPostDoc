# BANK-DEEP-10 Packet: C.75 SDF-Household Link

Date: 2026-05-19
Operation id: `OP-071`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C75-SDF-CONVENTION-LINK-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation links the banking C.75 sign conflict to the household/SDF work created earlier in
the run. The rendered C.75 paper equation contains a plus deposit-return term, while the primitive
SDF identity and YAML contain a minus term under the local log-deviation convention. The household
Euler/SDF packets sharpen why the sign convention cannot be treated as a local banking typo alone.

This is not a final paper-error claim. It is a dependency-link packet: C.75 adjudication depends on
the SDF naming convention inherited from the household/discounting object.

## Source Witnesses

- C.75 rendered source adjudication:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_05_c75_rendered_source_adjudication.md`.
- C.75 sign-convention exclusion ladder:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_08_c75_sign_convention_exclusion_ladder.md`.
- Household Euler/SDF local proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_02_euler_recursion_packet.md`.
- Household chapter integration:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_15_household_chapter_section_integration.md`.
- Paper SDF identity source:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2354-2362`.

## Link Logic

Paper source states the identity:

```text
(Lambda_t / Lambda_{t-1}) * R^d_t = 1.
```

Let `x_t` denote the log-deviation of the ratio `Lambda_t / Lambda_{t-1}`. Then:

```text
x_t + r^d_t = 0,
x_t = -r^d_t.
```

If the banker's `Omega` equation uses this ratio as the SDF component, the deposit-return
contribution is:

```text
Omega * x_t = -Omega * r^d_t.
```

This is the YAML-minus world. The rendered paper C.75 plus world survives only if C.75 uses a
different object, for example an inverse SDF ratio or a sign-reversed `r^d`, and that convention is
not yet evidenced in C.53/C.74/C.75.

## MathDevMCP Evidence

MathDevMCP certified:

```text
OM*rd - (-OM*rd) = 2*OM*rd.
```

Therefore plus and minus worlds are not generic aliases except under special cases such as `OM=0`
or `rd=0`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| C.75 sign can be adjudicated without household/SDF convention | `rejected` |
| YAML-minus world follows from the local SDF-ratio convention | `strengthened` |
| rendered paper-plus world is a generic alias | `rejected` |
| rendered paper-plus world is final typo | `blocked_pending_source_generation_or_convention_evidence` |
| inverse-SDF/sign-reversed-deposit world | `survives_as_child_node` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C75_sdf_household_dependency_explicit_plus_world_not_generic_alias
```

The banking chapter can now explain why C.75 is not merely a local sign issue: the sign touches the
SDF convention shared with the household Euler block.
