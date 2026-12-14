# Real-Side Proposition Packet Seed

Date: 2026-05-16T22:11:09+05:00
Dossier: `real_side_c58_c68`
Status: `blocked_pending_derivation`

## Research Question

Can the real-side BGS equations be derived or at least ranked using standard DSGE blocks:
investment adjustment costs, capital accumulation, variable utilization, production, marginal cost,
resource constraints, and Calvo price/wage frictions?

## Standard Template Witnesses

- Smets and Wouters (2007), AER, DOI 10.1257/aer.97.3.586: large estimated DSGE with real and
  nominal frictions, used here as template support for habit, investment adjustment, prices/wages,
  and shock processes.
- Christiano, Eichenbaum and Evans (2005), JPE, DOI 10.1086/426038: nominal rigidities, variable
  capital utilization, and dynamic response templates.

These sources are not BGS truth witnesses. They justify that the derivation tasks are standard
enough for an agent to attempt before blocking.

## Branch Evidence Already Available

- Iteration 6 real-side/YAML-parity branches survive static and timing diagnostics.
- Iteration 7 reaches a broad diagnostic source-parity frontier, including a 75-equation /
  75-variable branch (`bgs-branch-iter07-b`).
- These branches are diagnostic microscopes, not solved models.

## Required Proposition Work

| Proposition target | Primitive object | Current branch evidence | Next mathematical test |
| --- | --- | --- | --- |
| Investment adjustment | investment FOC and Tobin-Q relation | iter06/iter07 branches include `i`, `q`, `qf`, `eps_i` variants | derive log-linear FOC and compare residual mapping |
| Capital accumulation | physical/effective capital law | branch variables include `k`, `kf`, `keff`, `keff_f`, `u` | separate physical and utilization-adjusted capital worlds |
| Production/marginal cost | Cobb-Douglas production and factor pricing | branch variables include `y`, `mc`, `w`, `rk`, `mpk` | derive factor-price equations and test effective-capital mapping |
| Resource constraint | goods-market clearing | branch source parity exists but closure not proved | derive steady resource identity and normalize by output |
| Price/wage Phillips curves | Calvo blocks | paper/YAML witnesses exist but primitive proof absent | derive or cite standard Calvo forms and compare coefficients |

## Blocked-Status Justification

The real-side dossier is not blocked because the agent lacks a path. It is blocked because the
current pass only created the research targets and branch evidence object. The next Phase 10a loop
should execute the derivations above and either admit local propositions or reject branch worlds.
