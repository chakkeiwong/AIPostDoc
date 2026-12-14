# ZLB/OBC Baseline Layer

Date: 2026-06-14

Package:

```text
BGS_SOURCE_MATH_BASELINE_AND_DELTA_ATLAS_BEFORE_DEBUG
```

## Role

The ZLB/OBC layer is a method and constraint layer. It is not the economic foundation and it is
not a substitute for GK2013 or SW/Pfeifer. Its job is to prevent a false simplification:

```text
BGS is not just a linear SW+GK model with an ordinary Taylor rule.
```

BGS has a notional policy-rate rule, an actual constrained policy rate, and solution/inference
machinery for occasionally binding constraints. This package inspects that structure statically
only. It does not run pydsge, Dynare, OccBin, likelihood, posterior, EnKF, MCMC, or any simulation.

## Source Inputs

| input_id | source | role |
| --- | --- | --- |
| `GI2015-NOTE` | `05_pi_reading_notes/gi2015_occbin_pi_reading_note.md` | OccBin two-regime conceptual and software method |
| `BS2020-NOTE` | `05_pi_reading_notes/boehl_strobel_2020_zlb_pi_reading_note.md` | ZLB spell-duration and nonlinear inference lineage |
| `BOEHL2021-NOTE` | `05_pi_reading_notes/boehl_2021_obc_pi_reading_note.md` | closed-form OBC solution method |
| `DYNARE-OCCBIN-EXAMPLE` | `03_code_and_replication_sources/dynare_occbin_example.mod` | static Dynare OccBin syntax witness |
| `BGS-YAML` | `03_code_and_replication_sources/bgs_rnk_exo.yaml` | BGS constrained-rate static witness |

## Economic Constraint Versus Method

| object | economic meaning | method meaning | BGS handoff |
| --- | --- | --- | --- |
| notional rate | policy rule target before the bound | unconstrained reference rule | BGS YAML line 139 defines `rn` |
| actual rate | policy rate after the bound is imposed | regime-dependent realized rate | BGS YAML declares `constrained: [r]` and constraint `r = rn` |
| lower bound | nominal policy rate cannot fall below the bound | inequality that selects a regime or spell | BGS paper records ZLB max operator in Appendix C |
| OBC regime | economy can switch between slack and binding states | piecewise-linear or closed-form spell solution | GI2015 / Boehl methods |
| inference through ZLB | data likelihood depends on nonlinear constrained transition | EnKF/smoothing/MCMC machinery in method layer | no-run boundary in this package |

## GI2015 OccBin Comparator

The GI2015 reading note records the two-regime method:

```text
reference regime M1
alternative/binding regime M2
common linearization point
finite return to reference regime under no future shocks
guess-and-verify over regime sequences
```

The generic source math is represented as regime-specific linear systems. A compact notation for
the source idea is:

```text
M1: A1 E_t X_{t+1} + B1 X_t + C1 X_{t-1} + E1 eps_t = 0
M2: A2 E_t X_{t+1} + B2 X_t + C2 X_{t-1} + D2 + E2 eps_t = 0
```

For BGS, this does not tell us the bank/QE economics. It tells us that the policy-rate bound must
be handled as a regime-dependent constraint, not as a normal linear Taylor-rule residual.

## Dynare OccBin Static Syntax Witness

The local Dynare example is not a BGS model. It is a syntax witness showing the bind/relax pattern.
Relevant static anchors:

| source lines | static method witness |
| --- | --- |
| lines 67-106 | equations can be tagged with `bind` and `relax` regimes |
| lines 108-110 | `occbin_constraints` names constraints and supplies bind/relax inequalities |
| lines 136-137 | `occbin_setup` and `occbin_solver` are solver calls |

This tells Phase 2 that any later BGS executable plan must decide how BGS's `r`/`rn` relation
maps into a binding and relaxing condition. It does not authorize running Dynare or pydsge here.

## Boehl-Strobel 2020 Method Lineage

The Boehl-Strobel note records a method for medium-scale DSGE estimation with a ZLB:

```text
linear rational-expectations model
constrained policy rate represented by a max operator
expected ZLB spell duration affects the transition
closed-form state-space representation conditional on spell duration
EnKF likelihood and posterior sampling are later inference machinery
```

The note's compact source object is:

```text
r_t = max{m x_t, rbar}
```

or, more generally, a constrained policy-rate rule embedded in a state vector. For BGS, this maps
to the Appendix C/YAML distinction between a notional policy rate and a constrained actual rate.

Current status:

```text
METHOD_LAYER_STATIC_ONLY
NO_ENKF_OR_POSTERIOR_RUN
NO_ZLB_SOLUTION_CERTIFIED
```

## Boehl 2021 Closed-Form OBC Method

The Boehl 2021 note records the later computational method:

```text
linearized first-order conditions with max constraints
closed-form expected trajectories conditional on expected constraint duration
search over duration pairs
equilibrium-selection assumption when multiple duration pairs satisfy conditions
```

This is relevant to BGS because it explains why BGS can in principle estimate a medium-scale model
through a binding ZLB episode. It is not evidence that our local candidate model is correct.

## BGS Static Constraint Witness

BGS YAML provides a minimal static hook:

```text
declarations:
    constrained: [r]
```

and the constraint block states:

```text
r = rn
```

The notional policy rule is:

```text
rn = rho*rn(-1)
     + (1-rho)*(phi_pi*Pi + phi_y*y_gap
     + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1)))
     + eps_r
```

Source anchors:

- BGS YAML lines 7-10 for constrained variable declaration;
- BGS YAML lines 138-144 for policy rule and constraint block;
- BGS reading note for Appendix C.39-C.40 and C.80.

This is a static witness, not a complete solution specification. The atlas should therefore keep
three distinct objects:

```text
notional rule rn
actual constrained rate r
OBC/ZLB solution method
```

## Phase 2 Handoff

Phase 2 should treat ZLB/OBC evidence as answering this question:

```text
Where does BGS depart from ordinary linear Taylor-rule dynamics, and what method-layer objects must
be preserved before any runtime debugging?
```

It must not treat this evidence as:

```text
proof that a BGS candidate solves the ZLB correctly
proof that pydsge or Dynare can run the model
permission to run likelihood or posterior code
evidence for the empirical QE claim
```

