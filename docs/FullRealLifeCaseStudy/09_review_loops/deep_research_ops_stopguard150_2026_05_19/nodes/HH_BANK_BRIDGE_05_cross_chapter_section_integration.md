# HH-BANK-BRIDGE-05 Packet: Household-Banking Cross-Chapter Section Integration

Date: 2026-05-19
Operation id: `OP-095`
Primary node: `HH-BANK-BRIDGE-01`
Selected node: `CH-HH-BANK-CROSS-CHAPTER-SECTION-INTEGRATION-01`
Target chapters: Household block; banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation assembles the household/banking bridge into a partial cross-chapter section. It does
not replace the existing household or banking sections. It supplies the missing dependency layer
that explains why C.52/C.57 household normalization and C.75 banking sign adjudication must be
resolved together.

## Section Candidate: Household SDF To Banking Sign Convention

### Admitted Subclaims

1. **The C.75 sign issue is cross-chapter.** It depends on C.53/C.74/C.75 source lines and the
   household SDF convention, not only on the displayed C.75 equation.
2. **The C.57 fork is mathematically real.** Rendered `h*gamma` and YAML `h/gamma` fractions are
   not generic aliases under the same variables.
3. **The YAML-minus C.75 world is dominant locally.** Under the SDF-ratio convention
   `Lambda_t/Lambda_{t-1}`, the deposit-return contribution is negative.
4. **The rendered-plus C.75 world still has fair rescue branches.** Inverse SDF or deposit-sign
   reversal worlds survive until source-generation/convention evidence prunes them.
5. **The final typo claim is blocked.** Current evidence is strong enough to rank worlds, not to
   make a definitive paper-error claim.

### Rejected Shortcuts

| Shortcut | Reason rejected |
| --- | --- |
| C.75 sign is a local banking-only typo question | household SDF convention is upstream |
| C.57 non-equivalence decides C.75 | the full multiplier-to-SDF bridge remains missing |
| plus/minus C.75 are harmless aliases | difference is generically `2*OM*rd` |
| blocked C.75 means no research progress | world ranking and promotion/pruning tests are substantive |
| final typo can be claimed from rendered PDF alone | source-generation/convention alternatives remain live |

### Blocked Bridges

| Bridge | Current blocker | Next child |
| --- | --- | --- |
| full household multiplier normalization | incomplete nonlinear-to-linear derivation | `CH-HH-MULTIPLIER-NORMALIZATION-02` |
| C.57 source-generation | no source TeX/source-generation rule | `CH-HH-C57-SOURCE-GENERATION-01` |
| C.75 source-generation/sign convention | inverse-SDF and sign-reversal worlds unpruned | `CH-BANK-C75-SDF-SOURCE-GENERATION-01` |
| final paper-error claim | competing convention worlds survive | blocked until tests in HH-BANK-BRIDGE-04 pass |

## Chapter Readiness Delta

Household/banking bridge readiness improves to:

```text
partial_cross_chapter_sdf_sign_section_with_world_ranking_and_tests
```

This section is thesis-useful because it prevents the household and banking chapters from making
incompatible local claims about the same SDF/deposit-return convention.
