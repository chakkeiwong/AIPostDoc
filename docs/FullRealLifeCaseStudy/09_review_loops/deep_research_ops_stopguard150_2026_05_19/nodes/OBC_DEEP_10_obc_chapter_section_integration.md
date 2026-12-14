# OBC-DEEP-10 Packet: OBC/QE Chapter Section Integration

Date: 2026-05-19
Operation id: `OP-085`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-OBC-CHAPTER-SECTION-INTEGRATION-01`
Target chapter: OBC and QE policy semantics
Target class: `chapter_package`

## Operation Summary

This operation assembles the OBC/QE findings into a partial chapter-section candidate. It is not a
runtime validation report and not a claim that any OBC `.mod` branch is implementation ready. It is
a scholarly synthesis of what the diagnostic worlds teach and why promotion remains blocked.

## Section Candidate: Lower-Bound And QE Gap Semantics

### Admitted Local Subclaims

1. **The source has a constrained-rate structure.** YAML declares `r` as constrained, defines the
   shadow-rate rule `rn`, and supplies a source placeholder `r=rn` inside a constraint block.
2. **The lower-bound object is explicit.** YAML defines `x_bar` from steady nominal-rate objects and
   `elb_level`.
3. **The diagnostic portfolio has three distinct worlds.** Placeholder, product-zero, and literal
   max branches each test a different aspect of the OBC representation.
4. **Product-zero residual success is insufficient.** It can pass on wrong-branch assignments unless
   inequalities and regime selection are present.
5. **The QE feedback equations use the OBC gap.** In nonzero QE feedback worlds, the gap `r-rn`
   must be preserved and typed before any substitution.
6. **Baseline zero-feedback calibration is different from structural irrelevance.** The local YAML
   baseline sets `phi_qeb=phi_qek=0`, muting the direct feedback coefficient, but that does not
   license erasing the gap in nonzero policy-counterfactual worlds.

### Rejected Shortcuts

| Shortcut | Reason rejected |
| --- | --- |
| `r=rn` placeholder is an ordinary global equality | loses constrained-regime semantics |
| product-zero equality proves lower-bound runtime | lacks inequalities and regime selection |
| literal `max` branch proves implementation readiness | parser/evaluator fails closed on unsupported call |
| baseline zero `phi_qe` makes OBC gap irrelevant | only true for direct feedback in the baseline calibration |
| diagnostic OBC `.mod` portfolio is implementation ready | runtime and typed inspector gates are blocked |

### Blocked Bridges

| Bridge | Current blocker | Safe next research/tool child |
| --- | --- | --- |
| runtime OBC validation | pydsge runtime not run; forbidden in current scope | `TOOL-TYPED-OBC-RUNTIME-INSPECTOR-01` |
| product-zero promotion | missing inequalities/regime selection | `TOOL-COMPLEMENTARITY-COUNTEREXAMPLE-CHECKER-01` |
| nonzero QE feedback branch | no typed runtime gap trace | `CH-OBC-QE-GAP-RUNTIME-TRACE-01` |
| implementation-ready `.mod` | OBC, data, steady-state, determinacy badges blocked | `CH-DYN-OBC-DATA-BADGE-INTEGRATION-01` |

## `.mod` Candidate Implications

The OBC `.mod` branches should remain in the portfolio as diagnostic candidates with these labels:

| Candidate branch | Honest role |
| --- | --- |
| `bgs-branch-iter09-obc-placeholder` | source-placeholder witness |
| `bgs-branch-iter09-obc-product` | arithmetic complementarity diagnostic |
| `bgs-branch-iter09-obc-max` | semantic benchmark / fail-closed parser witness |

None should be promoted to implementation-ready status without typed runtime evidence.

## Chapter Readiness Delta

OBC readiness improves from:

```text
typed_obc_schema_with_baseline_zero_phi_and_nonzero_gap_worlds_separated
```

to:

```text
partial_obc_qe_chapter_section_with_diagnostic_portfolio_and_runtime_promotion_blocked
```

This is thesis-useful partial substance: it explains the lower-bound mechanism, ranks diagnostic
worlds, and preserves the exact next tests.
