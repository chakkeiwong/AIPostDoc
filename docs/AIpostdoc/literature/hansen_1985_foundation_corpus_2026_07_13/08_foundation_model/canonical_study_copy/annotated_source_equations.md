# Annotated Hansen Source Equations

Date: 2026-07-13

Full derivations: ../../07_derivation_notes/hansen_1985_derivations.md

## Equations (1)-(4): State And Feasibility

The source puts k[t], not k[t+1], in production. Equation (3) defines the next
state. This distinction is decisive when code reports a capital correlation.

Equation (4) is in levels with a nonzero-mean positive innovation. Centering
around E(lambda)=1 gives a zero-mean AR(1); taking logs is another local step.

## Equations (5)-(8): Divisible Benchmark

Equation (5) makes individual leisure curvature explicit. Equations (6)-(8)
move from household to planner and Bellman problems. Required compressed FOCs:

    1/c[t] = beta*E[t]((r[t+1]+1-delta)/c[t+1])
    (1-theta)*y[t]/h[t] = A*c[t]/(1-h[t]).

## Equations (9)-(14): Indivisible Mechanism

Equation (9) averages over work outcomes. Equation (10) maps probability into
aggregate hours. Substitution produces equation (14), up to a constant:

    log(c[t]) + B*(1-h[t])
      = log(c[t]) - B*h[t] + constant.

The labor FOC is (1-theta)*y[t]/h[t] = B*c[t]. The high aggregate response is
a lottery-convexified allocation property, not individual intensive-margin
elasticity.

## Appendix (A.1)-(A.7)

Actuarially fair insurance plus strict concavity equalizes consumption and
capital across employment states. Full insurance reduces the problem to
equation (12). Observability and enforceability are required.

## Footnotes 15-18

- Footnote 15 supplies steady-state formulas.
- Footnote 16 defines finite approximation scales and sensitivity.
- Footnote 17 explains shock calibration.
- Footnote 18 defines the HP objective and LAMBDA=1600.

These footnotes are part of the executable contract.
