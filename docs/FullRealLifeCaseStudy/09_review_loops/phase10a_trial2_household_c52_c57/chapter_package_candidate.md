# Trial-2 Chapter Package Candidate: Household Habit-Growth And Portfolio Conditions

Date: 2026-05-17
Dossier target: narrowed household subblock inside C.52-C.57
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This chapter package does not claim to solve the full BGS household block. It tests a narrower and
useful question:

> Can the habit-growth convention and household portfolio conditions in C.52-C.57 be put into a
> self-contained, source-backed, mathematically auditable form?

For this narrow question the answer is partly yes:

1. The C.52 paper witness, YAML witness, and diagnostic Dynare branch agree on an `h/gamma`
   habit-growth convention.
2. The C.57 paper witness visibly uses `h gamma`, while YAML and diagnostic branches use
   `h/gamma`.
3. Under the same normalized consumption variable, the `h gamma` and `h/gamma` C.57 readings are
   not generically equivalent.
4. C.55-C.56 have a primitive-compatible quadratic portfolio-adjustment-cost route and a direct
   YAML/diagnostic counterpart.

The parent household C.52-C.57 dossier remains blocked because this package does not finish the
full consumption Euler derivation, the full RANK/H2M aggregation mapping, or a definitive C.57 typo
claim.

## Economic Background

The household side of the BGS model connects consumption smoothing, habit formation, labor supply,
deposit returns, and household portfolio holdings of capital and government bonds. For implementation
work this block is unusually important: a one-symbol change in the habit-growth object changes the
marginal rate of substitution, the wage Phillips curve driver, and the state variables needed by a
Dynare or TFP implementation.

The BGS appendix says that, except for C.55, C.56, and the capital-return equation, the
non-financial block is identical to Smets and Wouters (2007). That statement is useful background,
but it is not a proof of the BGS equations. The equations still need source witnesses and local
derivations.

## Source Witnesses

See `source_witness_packet.md` for the full witness table. The essential witnesses are:

- rendered page 54 crop for C.52-C.56;
- rendered page 55 crop for C.57;
- YAML lines 27, 29, 30, 34, and 35;
- diagnostic branch `bgs-branch-iter07-b` lines 32-44 and 182-187.

The witness conflict is narrow: C.52 and all implementation-side witnesses use `h/gamma`, while
paper C.57 uses `h gamma`.

## Notation And Timing

See `notation_timing_dictionary.md` for the full table. The key convention is current-trend
normalization. If the trend is `A_t = gamma A_{t-1}` and normalized consumption is

```text
c_t^n = C_t / A_t,
```

then lagged consumption expressed in current trend units is

```text
C_{t-1}/A_t = (C_{t-1}/A_{t-1}) / gamma = c_{t-1}^n / gamma.
```

Thus an external habit object `h C_{t-1}` becomes `h c_{t-1}^n/gamma` in current normalized units.
This is the primitive reason an `h/gamma` term appears in balanced-growth normalized habit models.

## Assumptions For The Narrow Package

The following assumptions define the narrow object reviewed here:

1. The consumption variables in C.52 and the YAML C.52-style equation are current-trend normalized
   log deviations.
2. The comparison of C.57 readings is made under the same normalized consumption variable. If C.57
   secretly uses a different variable definition, that is a separate surviving world.
3. Household portfolio costs are locally quadratic around steady state:

```text
Phi_B(b_{h,t}) = (kappa_B/2) B_h b_{h,t}^2,
Phi_K(k_{h,t}) = (kappa_K/2) K_h k_{h,t}^2.
```

4. The one-period excess-return terms in C.55-C.56 are treated as source-witnessed linearized
   return differentials, not as a complete proof of the household stochastic discount factor.

## Proposition 1: Current-Trend Normalized Habit Produces `h/gamma`

### Statement

If consumption is normalized by the current trend `A_t`, with `A_t = gamma A_{t-1}`, then lagged
habit written in current units contributes an `h/gamma` coefficient.

### Proof

Let `C_t` be the level of consumption and `A_t` the deterministic gross-growth trend. Define
normalized consumption as `c_t^n = C_t/A_t`. The lagged level `C_{t-1}` in current-trend units is

```text
C_{t-1}/A_t = C_{t-1}/(gamma A_{t-1})
            = (1/gamma)(C_{t-1}/A_{t-1})
            = c_{t-1}^n/gamma.
```

Therefore a habit stock `h C_{t-1}` appears in the current normalized habit gap as

```text
h C_{t-1}/A_t = (h/gamma) c_{t-1}^n.
```

This proves the local normalization claim.

### Witness Comparison

The rendered C.52 witness uses `h/gamma` in its lag and coefficient terms. YAML line 27 and
diagnostic branch `bgs-branch-iter07-b` lines 32-35 use the same convention.

### Status

`proved_under_assumptions` for the normalization object. This does not prove the entire C.52 Euler
equation.

## Proposition 2: C.57 `h gamma` And `h/gamma` Are Not Generically Equivalent

### Statement

If the paper C.57 expression and YAML/diagnostic C.57 expression use the same normalized
consumption variable, then the `h gamma` and `h/gamma` readings are not generically equivalent.

### Proof

Compare the lag coefficients:

```text
paper coefficient  = - h gamma / (1 - h gamma),
YAML coefficient   = - (h/gamma) / (1 - h/gamma).
```

Equality of the positive fractions requires

```text
h gamma / (1 - h gamma) = (h/gamma)/(1 - h/gamma).
```

For `h != 0`, cross multiplication gives

```text
gamma (1 - h/gamma) = (1/gamma)(1 - h gamma),
gamma - h = 1/gamma - h,
gamma = 1/gamma,
gamma^2 = 1.
```

With positive gross trend growth, the generic solution is not `gamma = 1`; hence the two readings
cannot be silently interchanged in a growth-normalized model. Equivalently,

```text
h gamma - h/gamma = h (gamma^2 - 1)/gamma,
```

which is zero only under special cases such as `h = 0` or `gamma^2 = 1`.

### Witness Comparison

- C.57 rendered paper witness uses `h gamma`.
- YAML lines 29 and 30 use `h/gamma`.
- Diagnostic branch `bgs-branch-iter07-b` lines 40-44 uses `h/gamma`.
- The same diagnostic branch uses `h/gamma` for the flexible-side counterparts.

### Surviving Worlds

| World | Status | Interpretation |
| --- | --- | --- |
| `C57-TYPO-HGAMMA` | strong survivor, not final typo claim | paper C.57 should use `h/gamma`, matching C.52/YAML/diagnostic witnesses |
| `C57-DIFFERENT-NORMALIZATION` | review debt | paper C.57 may use a different consumption variable definition |
| `C57-GAMMA-ONE-APPROXIMATION` | rejected as general solution | only works as a special/degenerate convention |
| `C57-OCR-ONLY-ERROR` | weak survivor | rendered crop still shows `h gamma`, so OCR alone does not explain it |

### Status

`proved_local_non_equivalence`. A final author-error claim remains blocked.

## Proposition 3: C.55-C.56 Have A Primitive-Compatible Portfolio-Cost Route

### Statement

Quadratic household portfolio adjustment costs generate a first-order marginal wedge proportional
to the household asset-position deviation. This gives the structure of C.55-C.56.

### Proof

For government bonds, assume a local quadratic cost in the normalized deviation `b_{h,t}`:

```text
Phi_B(b_{h,t}) = (kappa_B/2) B_h b_{h,t}^2.
```

The marginal cost is

```text
d Phi_B / d b_{h,t} = kappa_B B_h b_{h,t}.
```

The household bond FOC equates this marginal cost to the scaled excess return on bonds over
deposits. With the paper/YAML return normalization, the local condition is

```text
kappa_B B_h b_{h,t} = (R^b/R)(r^b_{t+1} - r^d_t).
```

The capital-claim condition is identical in form:

```text
kappa_K K_h k_{h,t} = (R^k/R)(r^k_{t+1} - r^d_t).
```

These match rendered C.55-C.56 and YAML lines 34-35 under the mapping `kappa -> pac`,
`K_h -> KH`, and `B_h -> BH`.

### Status

`candidate_derivation` and `proved_by_witness_mapping` for the local wedge structure. It is not a
complete household-budget derivation because the discounting, budget multiplier, and full portfolio
problem are not fully reconstructed here.

## Hypothesis Tree And Rejected Worlds

| Hypothesis | Evidence | Decision |
| --- | --- | --- |
| C.52 and YAML line 27 share the `h/gamma` habit convention | paper C.52 crop, YAML line 27, diagnostic branch | accepted locally |
| C.57 paper `h gamma` equals YAML `h/gamma` under same variables | algebra above | rejected except special cases |
| C.57 paper `h gamma` is a final typo | source/YAML/diagnostic support is strong | not admitted; source TeX or stronger exclusion needed |
| C.57 uses a hidden different normalization | mathematically possible | survives as review debt |
| C.55-C.56 have no YAML counterpart | YAML lines 34-35 and branch lines 182-187 | rejected under portfolio-cost mapping |
| C.55-C.56 are fully derived household FOCs | local cost route exists | blocked pending full budget/SDF derivation |

## Implementation Implications

For diagnostic Dynare branches, the `h/gamma` household convention is the current best-supported
implementation-world candidate. However:

- a diagnostic `.mod` using `h/gamma` is not proof that BGS paper C.57 is wrong;
- C.57 should remain a branch node until source-level confirmation or a stronger variable-definition
  exclusion exists;
- C.55-C.56 can be included in diagnostic branches under the portfolio-cost mapping, but not used
  to claim full household optimality.

## Forbidden Claims

This package forbids the following claims:

- "The BGS household block is corrected."
- "C.57 is definitively a typo."
- "The Dynare branch is implementation-ready."
- "The full C.52 consumption Euler equation has been derived."
- "The RANK/H2M split has been fully reconciled with the compact paper block."

## Chapter Admission Request

This artifact requests Claude review under the following narrow question:

```text
Can this package be accepted as a narrow chapter_package_candidate for household habit-growth and
portfolio-condition subclaims, while keeping the parent household C.52-C.57 dossier blocked?
```

The desired outcome is not to unlock Phase 10 final assembly globally. The desired outcome is to
test whether the revised AI-postdoc governance can admit a narrow, honest, source-backed chapter
package without promoting the full BGS household block.

