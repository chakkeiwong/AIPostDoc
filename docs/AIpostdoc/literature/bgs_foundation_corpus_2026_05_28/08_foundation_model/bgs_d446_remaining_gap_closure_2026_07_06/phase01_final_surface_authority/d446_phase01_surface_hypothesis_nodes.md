# D446 Phase 01 Surface Hypothesis Nodes

Date: 2026-07-06 HKT

## Node Ranking

### H1: Restricted Active-Lambda Paper-Shadow Surface

Status: `current_restricted_surface_of_record`

Definition:

- direct `lamb_cbl*cbl` incentive-row term retained;
- `NU_CBL = 0`;
- lagged old-bank CBL cashflow retained;
- CBL AR(1), shock, observable, and zero-nominal-rate convention retained;
- source gamma prior for `lamb_cbl` restored.

Evidence:

- D283 accepts this as active surface-of-record with final blockers.
- D285 multipoint bridge evaluates four finite active-lambda points in pydsge
  and Dynare; all pass inherited likelihood residual tolerance.
- D285 worst absolute likelihood residual is about `0.3258014818303536` log
  units.

Allowed claim:

```text
restricted active-lambda paper-shadow reconstruction with bounded
pydsge-Dynare code evidence.
```

Forbidden claim:

```text
final full-BGS surface recovered.
```

### H2: Full Active-CBL / Full-54 Surface

Status: `true_blocked_under_current_evidence`

Definition:

- all intended BGS active-liquidity and full-parameter objects restored;
- five-object CBL contract resolved without changing claim target;
- matched pydsge/Dynare implementation evidence exists for that exact surface.

Blocker:

- current evidence does not supply a source-backed repair of `NU_CBL`,
  `lambda_CBL`, lagged cashflow, CBL state/observable, prior/support, and
  full-54 restoration as one coherent final surface.

Falsifier:

- a source-backed active-CBL/full-54 model file plus derivation and matched
  pydsge/Dynare diagnostics.

### H3: Total-CBL / Liquidity-Coefficient Reparameterization

Status: `extension_hypothesis_not_final_surface`

Definition:

- replace or reinterpret `lambda_CBL` by total liquidity coefficient
  `lambda_CBL + NU_CBL`, or choose a parameterization that zeroes total effect.

Why not promote:

- D83 shows the total coefficient is mathematically relevant, but reparameterizing
  it changes prior support and interpretation. D445 notes the total-zero value
  can fall outside the source gamma-prior support.

Required upgrade:

- explicit equivalence proof or model-change statement, prior/support contract,
  and matched implementation evidence.

### H4: No-CBL / Zero-Liquidity-Effect Robustness

Status: `robustness_or_no-go_hypothesis_not_final_surface`

Definition:

- zero one or more CBL structural channels while possibly retaining the CBL
  observable for data accounting.

Why not promote:

- the BGS source makes liquidity a paper primitive and the active-lambda surface
  restores positive support. A no-CBL branch can test robustness or no-go logic,
  but it is not source-faithful final BGS unless a narrowing decision is made.

Required upgrade:

- source-backed argument that the final claim target excludes active liquidity,
  or a committee decision to submit a restricted/no-CBL robustness report only.

## Phase 01 Provisional Decision

The only surface defensible under current evidence is H1, with explicit
nonclaims. H2 remains the final-BGS upgrade target but is true-blocked by the
five-object CBL contract. H3 and H4 remain useful scientific hypotheses, not
final-surface authority candidates.
