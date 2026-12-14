# Real-Side Primitive Derivation Packet

Date: 2026-05-16T22:52:18+05:00
Dossier: `real_side_c58_c68`
Status: candidate primitive derivations; parent dossier remains blocked.

## Proposition R1: Investment Adjustment Costs Generate A Tobin-Q Forward Equation

A standard investment adjustment cost can be written as

```text
K_t = (1-delta)K_{t-1} + [1 - S(I_t/I_{t-1})] I_t.
```

The investment FOC equates the marginal cost of investment today to expected future marginal value
through Tobin's `q`. Linearizing around `S(1)=S'(1)=0` gives a forward-looking relation involving
`i_t`, `i_{t-1}`, `E_t i_{t+1}`, and `q_t`, matching the qualitative C.58 object found in the
paper text witness. This is a template derivation, not yet a coefficient-level BGS proof.

## Proposition R2: Variable Utilization Separates Physical Capital And Effective Capital

If production uses effective capital

```text
K^eff_t = u_t K_{t-1},
```

then the log-linear effective-capital relation is

```text
k^eff_t = u_t + k_{t-1}.
```

This explains why branch variables `k`, `keff`, and `u` must not be silently conflated. It also
supports the Round 2 notation node that separates physical and effective-capital worlds.

## Proposition R3: Cobb-Douglas Production Gives Factor-Pricing Targets

For

```text
Y_t = A_t (K^eff_t)^alpha L_t^(1-alpha),
```

linearization gives

```text
y_t = a_t + alpha*k^eff_t + (1-alpha)*l_t.
```

Cost minimization gives marginal product and marginal-cost relations for `rk`, `w`, `mpk`, and
`mc`. These are the right primitive targets for the branch variables observed in iterations 6 and 7.

## Proposition R4: Calvo Price And Wage Equations Require Separate Proof Packets

Standard Calvo price and wage equations produce forward-looking Phillips-curve objects with
expected future inflation/wage inflation, lag/indexation terms, and marginal-cost or wage-markup
driving terms. The BGS real-side packet can use Smets-Wouters and CEE as templates, but coefficient
matches must be tested against paper/YAML witnesses before admission.

## Dossier Decision

Round 4 moves the real-side block from "diagnostic branch exists" to four primitive derivation
targets with local mathematical content. It still does not close C.58-C.68 because coefficient-level
paper/YAML comparison and page witnesses are absent.
