# Trial-2 Policy/QE/OBC C.80 Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Core Objects

| Symbol | Meaning | Timing/status | Witnesses |
| --- | --- | --- | --- |
| `r_t` / `r` | constrained policy rate | current lower-bound-constrained rate | C.80 crop; YAML constrained variable list |
| `r^n_t` / `rn` | notional/shadow/interior Taylor-rule rate | persistent state through `rn(-1)` in YAML | YAML line 139; branch reports |
| `x_bar` | lower-bound level | parameter/function of ELB level and steady nominal rate | YAML line 205 |
| `eps_r` | monetary policy shock | AR(1) shock process in YAML | YAML lines 127/139 |
| `eps_qe_b_GDP` | central-bank government-bond QE share | AR(2) policy/QE process | YAML lines 131/140 |
| `eps_qe_k_GDP` | central-bank capital-claim QE share | AR(2) policy/QE process | YAML lines 132/141 |
| `comp_gap` | arithmetic product-zero gap | diagnostic-only variable, not source BGS | iter09 product branch |

## Semantics Nodes

| Node | Mathematical object | Status |
| --- | --- | --- |
| `OBC-MAX` | `r = max(x_bar, rn)` | paper-rendered lower-bound semantics |
| `OBC-COMPLEMENTARITY` | `r >= x_bar`, `r >= rn`, `(r-x_bar)(r-rn)=0` | mathematically equivalent to max rule |
| `OBC-PRODUCT-ONLY` | `(r-x_bar)(r-rn)=0` without inequalities | arithmetic diagnostic only; incomplete |
| `OBC-PLACEHOLDER` | YAML/source `r=rn` inside constraint block | possible pydsge runtime placeholder; not standalone semantics |
| `OBC-LITERAL-MAX-DYNARE` | literal max in a diagnostic `.mod` | fail-closed unsupported translation gap |

## Timing Notes

- `rn` is persistent because the Taylor/shadow-rate equation includes `rn(-1)`.
- `r` is current constrained policy rate.
- `eps_qe_b_GDP` and `eps_qe_k_GDP` include AR(2) dynamics and policy-response terms.
- C.80 semantics should be attached to the policy block as typed metadata, not treated as a
  standard smooth equality.

## Forbidden Shortcuts

- Do not omit inequalities when claiming max-rule equivalence.
- Do not interpret `r=rn` as unconstrained policy without an OBC runtime tag.
- Do not treat unsupported literal `max` translation as evidence against the paper equation.
- Do not claim runtime semantics from static source diagnostics.
