# Node Report: CH-OBC-RUNTIME-01

Node: `CH-OBC-RUNTIME-01`
Primary family: OBC/lower-bound semantics
Target chapter: Policy, QE, and lower-bound/OBC block
Target class: `node_execution` and `mod_candidate_promotion`
Disposition: `expanded_runtime_blocked_with_typed_contract`

## Research Question

What OBC/lower-bound semantics can be honestly tested without running pydsge or external runtime
code, and how should the Dynare diagnostic candidates be ranked?

## Source Witnesses

1. YAML declares constrained variable `[r]`.
2. YAML model contains the constraint equation `r = rn`.
3. YAML parameter function defines `x_bar` as a lower-bound object.
4. Existing OBC diagnostic `.mod` fixtures:
   - `bgs-branch-iter09-obc-max`;
   - `bgs-branch-iter09-obc-product`;
   - `bgs-branch-iter09-obc-placeholder`.
5. MathDevMCP live checks could not certify product-zero equality under `r=xbar` or `r=rn` because
   assumption substitution is not applied.

## Typed OBC Contract

| Field | Contract value |
| --- | --- |
| constrained variable | `r` |
| unconstrained/shadow policy object | `rn` |
| lower-bound object | `x_bar` |
| intended complementarity alternatives | literal max, product-zero with inequalities, pydsge placeholder |
| required inequalities | `r >= x_bar`, `r >= rn`, `(r-x_bar)*(r-rn)=0` under max-style world |
| source placeholder | YAML `constraint: r = rn` with constrained variable metadata |
| runtime gate | blocked without pydsge/DynareMCP OBC inspector |

## Artifact Deltas

### OBC-DELTA-01: Placeholder World

The YAML equation `r = rn` is not interpreted as ordinary unconstrained policy behavior when paired
with `constrained: [r]`. It is a source-level placeholder world requiring pydsge OBC semantics.

### OBC-DELTA-02: Literal Max World

The literal max candidate `r = max(x_bar, rn)` is mathematically interpretable but not a standard
linear Dynare equation. It is a diagnostic semantic witness, not implementation readiness.

### OBC-DELTA-03: Product-Zero World

The product-zero candidate captures the equality part of complementarity but is incomplete without
inequalities. It can reject some false worlds but cannot certify lower-bound runtime behavior.

### OBC-DELTA-04: Inequality Gate

Any OBC promotion badge must include inequalities or an explicit runtime representation that
enforces them. Product-zero residuals alone are insufficient.

### OBC-DELTA-05: Assumption-Rewrite Tool Gap

MathDevMCP returned unverified status for `(r-xbar)*(r-rn)=0` under both `r=xbar` and `r=rn`. This
does not refute the algebra; it exposes a missing assumption-substitution path.

### OBC-DELTA-06: Runtime Gate

The runtime badge remains blocked because pydsge execution is forbidden and no local OBC inspector
is available. The correct output is a typed inspector requirement.

### OBC-DELTA-07: Dynare Candidate Ranking

The three OBC candidates rank as:

1. placeholder fixture: source-faithful but runtime-unvalidated;
2. product-zero fixture: algebraic complementarity witness but inequality-incomplete;
3. literal max fixture: semantic benchmark but not a production Dynare linear model.

### OBC-DELTA-08: Chapter Readiness

The OBC chapter remains accepted only as mathematical semantics plus typed contract. It is blocked
from runtime or implementation claims.

### OBC-DELTA-09: QE Link

The QE feedback equations depend on `(r-rn)` gaps. Therefore OBC runtime semantics are not local to
the policy equation; they affect QE shock process interpretation.

### OBC-DELTA-10: No Hidden Assumption Rule

The run must not silently set `r=rn`, `r=x_bar`, or `rn>=x_bar` as a global closure. Each is a
candidate world or regime condition.

## Child Nodes

| Child | Purpose |
| --- | --- |
| `CH-OBC-INSPECTOR-01` | specify a typed OBC inspector schema |
| `CH-OBC-REGIME-01` | derive regime-specific implications under binding/nonbinding worlds |
| `CH-OBC-QE-GAP-01` | connect OBC gap semantics to QE feedback equations |
| `TOOL-ASSUMPTION-REWRITE-01` | add MathDevMCP assumption-substitution acceptance test |

## Claim Status Changes

- OBC product-zero world is demoted from possible runtime semantics to equality-only witness.
- YAML placeholder world remains source-faithful but runtime-blocked.
- OBC runtime badge remains blocked with a precise tool requirement.

