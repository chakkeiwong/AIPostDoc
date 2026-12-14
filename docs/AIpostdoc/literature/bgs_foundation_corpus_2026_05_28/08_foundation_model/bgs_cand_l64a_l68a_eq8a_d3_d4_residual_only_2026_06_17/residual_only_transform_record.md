# Residual-Only Transform Record

Date: 2026-06-17

## Transform Mechanism

Generator:

```text
run/generate_residual_only_variants.py
```

Generated files:

| file | probe assignments |
| --- | --- |
| `cand_l64a_l68a_eq8a_zero.mod` | zero |
| `cand_l64a_l68a_eq8a_probe_l64.mod` | `rd=0.01` |
| `cand_l64a_l68a_eq8a_probe_l68.mod` | `k=0.01,b=0.02,kb=0,bb=0` |
| `cand_l64a_l68a_eq8a_probe_eq8.mod` | `eps_i=0.01` |
| `cand_l64a_l68a_eq8a_probe_guard.mod` | `eps_qe_b=0.01,eps_qe_k=0.02,cbl=0.03` |

## Allowed Changes

The generated files differ from the D0-D2 source copy only by:

1. disabling active `steady`, `check`, and `model_diagnostics` commands in isolated copies;
2. retaining exactly one active `resid(1);` command;
3. for D4 probe files, changing only the declared initval assignments listed above.

## Hashes

```text
a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c  D0-D2 source candidate
0e4c4e81f4013149d963677a8ddc030df8131a0de657ae33abf5fefdd66ed658  cand_l64a_l68a_eq8a_zero.mod
85d83adb5162b426be7d6a710d88a294de1c7ba66aa596547d53b9102186b264  cand_l64a_l68a_eq8a_probe_l64.mod
2d757ee0b6063d598a33ffcd87b17ee2e5b810b897aea39b2f392e0cee3f28e9  cand_l64a_l68a_eq8a_probe_l68.mod
fbd60c2d0a61246763ff783e42eb71cadf84ad9d1784fa1ac9a6de3a0481c79e  cand_l64a_l68a_eq8a_probe_eq8.mod
74847773628b8a91fbf175a65bc8ee412e3f0d94a2573742aa5377323ee31c35  cand_l64a_l68a_eq8a_probe_guard.mod
```

## Safety Scans

| scan | result |
| --- | --- |
| active `resid(1);` | PASS: exactly one in each generated file |
| active `steady;` | PASS: absent |
| active `check;` | PASS: absent |
| active `model_diagnostics;` | PASS: absent |
| simulation/estimation/perfect-foresight commands | PASS: absent |
| source `.mod` edited | PASS: no, source copied by reading only |
| YAML edited | PASS: no |

## Transform Verdict

```text
ISOLATED_RESIDUAL_ONLY_TRANSFORM_PASS
SOURCE_EMBEDDED_STEADY_CHECK_MODEL_DIAGNOSTICS_HAZARD_REPAIRED_IN_ISOLATED_COPIES
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
```

