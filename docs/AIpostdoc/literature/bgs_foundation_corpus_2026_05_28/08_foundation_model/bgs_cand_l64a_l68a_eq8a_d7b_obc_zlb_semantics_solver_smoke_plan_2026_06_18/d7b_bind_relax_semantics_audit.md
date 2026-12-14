# D7b Bind/Relax Semantics Audit

## Intended Lower-Bound Semantics

The local OBC proposition packet records the leading semantics as:

```text
r = max(x_bar, rn)
```

with the complementarity/disjunction interpretation:

```text
r >= x_bar
r >= rn
(r - x_bar)*(r - rn) = 0
```

For a max lower-bound rule:

| condition | selected equation |
| --- | --- |
| `rn >= x_bar` | `r = rn` |
| `rn < x_bar` | `r = x_bar` |

## D7 Adapter Rows

The D7 isolated adapter contains:

```text
[name='NRP-028 constrained rate slack OBC_ZLB_ADAPTER_D7 YAML-L143-L144', relax='ZLB']
r = rn;

[name='NRP-028 constrained rate binding OBC_ZLB_ADAPTER_D7 BGS-C80', bind='ZLB']
r = x_bar;

occbin_constraints;
  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;
end;
```

This matches the max-rule truth table.

## Source-Witness Comparison

| witness | implication | D7b status |
| --- | --- | --- |
| BGS YAML `constrained: [r]` | `r` is the constrained object | matched by adapter comments and rows |
| YAML policy row `rn = ...` | `rn` is the notional rule/selector | matched by bind/relax inequalities |
| YAML constraint block `r = rn` | source-level placeholder/slack equation | matched by `relax='ZLB'` row |
| pydsge docs | max constraint represented as equality to shadow variable with bound `x_bar` | matched as source semantics; not a runtime pydsge test |
| prior typed OBC fixture | product-zero alone is insufficient; inequality metadata is required | matched by explicit `occbin_constraints` |
| Dynare OccBin syntax witness | bind/relax tagged equations plus `occbin_constraints` | matched syntactically by D7 parser result |

## Potential Confusion Resolved

Some derivation prose writes the lower-bound threshold as zero after normalizing around the lower
bound. The executable YAML/candidate uses a different measurement convention: `r=0` maps to
`FFR=conster`, and the lower bound maps to `r=x_bar=elb_level-conster`. D7b therefore keeps the
adapter in YAML/candidate units and does not replace `x_bar` by zero.

## Verdict

```text
D7B_BIND_RELAX_SEMANTICS_PASS_WITH_LIMITS
```

The D7 adapter's bind/relax direction is semantically coherent for the source-supported
`r=max(x_bar,rn)` interpretation.

Limits:

```text
NO_SOLVED_PATH_VALIDATED
NO_DYNARE_OCCBIN_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_QE_POLICY_EFFECT_VALIDATED
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS
```

