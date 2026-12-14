# REAL-DEEP-17 Packet: Real-Side Chapter Section Integration

Date: 2026-05-19
Operation id: `OP-080`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-CHAPTER-SECTION-INTEGRATION-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation assembles the real-side findings into a partial chapter-section candidate. It is not
a final real-side derivation. It groups local proofs, source mappings, rejected shortcuts, and
remaining primitive derivation debts so Phase 10 can use the material without stitching isolated
packets together mechanically.

## Section Candidate: Real-Side Block Status

### Admitted Local Subclaims

1. **Price and wage Calvo coefficient algebra.** YAML `kappa` and `kappa_w` match the rendered paper
   coefficients under the BGS mapping. Evidence: `REAL_DEEP_08` and `REAL_DEEP_09`.
2. **Investment q-loading.** YAML C.58 q coefficient matches the rendered paper coefficient under
   `betabar*gamma` and `phiss = S''`. Evidence: `REAL_DEEP_10`.
3. **Capital survival and investment share.** The YAML `k_1` identities certify the survival and
   replacement-share interpretation. Evidence: `REAL_DEEP_12`.
4. **Effective capital and marginal cost.** YAML `keff = k(-1)+cap` locally maps the paper C.60/C.63
   object into the Calvo marginal-cost driver. Evidence: `REAL_DEEP_13`.
5. **Utilization/MPK inverse.** The YAML utilization equation is algebraically connected to the
   paper C.64 relation. Evidence: `REAL_DEEP_14`.
6. **Return-on-capital structure.** Paper C.62 and YAML share the local return structure once
   effective capital is mapped. Evidence: `REAL_DEEP_15`.
7. **Investment-shock coefficient target.** Substituting `k_1` gives the simplified coefficient
   target `(1+betabar*gamma)*(gamma-1+delta)*gamma*phiss`. Evidence: `REAL_DEEP_16`.

### Rejected Shortcuts

| Shortcut | Reason rejected |
| --- | --- |
| coefficient algebra proves full Calvo primitive derivation | nonlinear reset FOCs still missing. |
| q-loading proof proves full investment FOC | adjustment-cost primitive still missing. |
| return-on-capital structural match proves rental-return primitive | utilization and price normalization still missing. |
| `k_1` identities prove shock coefficient primitive | shock coefficient target is algebraic, not primitive-derived. |

### Blocked Bridges

| Bridge | Current blocker | Safe next research child |
| --- | --- | --- |
| price Calvo primitive | reset FOC and Kimball loglinearization not derived | `CH-REAL-CALVO-PRICE-RESET-FOC-01` |
| wage Calvo primitive | wage reset FOC and labor-packer demand not derived | `CH-REAL-CALVO-WAGE-RESET-FOC-01` |
| investment FOC | nonlinear adjustment-cost derivation incomplete | `CH-REAL-INVESTMENT-FOC-PRIMITIVE-01` |
| utilization/return primitives | utilization cost and rental return normalization incomplete | `CH-REAL-UTILIZATION-RETURN-PRIMITIVE-01` |

## Chapter Readiness Delta

Real-side readiness improves from:

```text
calvo_coefficient_mismatch_pruned_and_capital_share_identities_certified
```

to:

```text
partial_real_side_chapter_section_with_coefficients_source_mappings_and_primitive_debts
```

This is a useful partial scholarly section. It teaches the reader which real-side equations have
local algebraic support and which primitive derivations still need deeper work.
