# REAL-SG300-063: C.58 FOC Loglinear Skeleton

Date: 2026-05-19
Operation id: `OP-063`
Selected node: `REAL-C58-FOC-DERIVE-02`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

How far can the C.58 investment equation be derived from the C.11 FOC without overclaiming?

## Skeleton

Let `x_t = I_t/I_{t-1}`. Around the steady state, `S=0` and `S'=0`, so only the second derivative
of the adjustment-cost function matters at first order. The current FOC term contributes a loading
on the current change in investment, while the expected future term contributes a loading on the
future change in investment:

```text
current term:  - S'' * (i_t - i_{t-1})
future term:   discounted S'' * E_t(i_{t+1} - i_t)
```

Collecting terms gives a second-order investment law of the same structural form as C.58:

```text
i_t = a_- i_{t-1} + a_+ E_t i_{t+1} + a_q q_t + shock/load terms.
```

C.58 and YAML specify:

```text
a_- = 1/(1+betabar*gamma)
a_+ = betabar*gamma/(1+betabar*gamma)
a_q = 1/((1+betabar*gamma)*gamma^2*S'')
```

## Remaining Proof Debt

The source FOC supports the shape of C.58, but this run has not fully certified:

- the exact discount object turning the future loading into `betabar*gamma`;
- the exact `gamma^2` placement;
- the sign and location of `v_i`/`eps_i`;
- the link between C.58 and C.59's capital accumulation shock term.

## Claim Delta

The branch advances from "source witness only" to "FOC-shape derivation skeleton." It still cannot
claim full primitive derivation.
