# REAL-SG300-062: C.11 FOC Source Completion Packet

Date: 2026-05-19
Operation id: `OP-062`
Selected node: `REAL-C58-FOC-DERIVE-02`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What source evidence is available for deriving C.58 from the capital-producer problem?

## Source Witnesses

C.11 gives the capital accumulation law with adjustment cost:

```text
K_t = (1-delta)K_{t-1} + v_{i,t}(1 - S(I_t/I_{t-1})) I_t.
```

The same source paragraph states:

```text
S = 0, S' = 0, S'' > 0
```

in steady state. The capital producer's role is to choose investment, and the text prints a
nonlinear first-order condition containing:

```text
1 = Q_t v_{i,t}[1 - S(I_t/I_{t-1}) - S'(I_t/I_{t-1}) I_t/I_{t-1}]
    + E_t Lambda_{t,t+1} Q_{t+1} v_{i,t+1} S'(I_{t+1}/I_t) (I_{t+1}/I_t)^2.
```

## Claim Delta

The real-side branch now has a direct source witness for the full nonlinear FOC target. The previous
gap "exact capital producer objective and discounting object" is narrowed: the source provides the
FOC form, but the run still must derive the exact loglinear coefficients and the investment-shock
placement.
