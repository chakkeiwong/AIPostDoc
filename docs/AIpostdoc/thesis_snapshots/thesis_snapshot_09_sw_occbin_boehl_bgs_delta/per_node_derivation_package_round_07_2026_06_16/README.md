# BGS Round 7 Per-Node Derivation Package

Date: 2026-06-16

Plan record:

```text
docs/plans/bgs_per_node_latex_derivation_package_plan_2026_06_09.md
CURRENT_LIVE_BRANCH_PER_NODE_PACKAGE_ROUND7
```

## Purpose

This package updates the older 2026-06-09 three-node derivation package after
the Round 6 Appendix C.22-C.96 source row table, derivation ladder, and PDF
repair. It is a no-runtime mathematical branch package. It does not create or
authorize a `.mod`, YAML edit, Dynare run, pydsge run, simulation, estimation,
or singleton corrected BGS model.

## Contents

| artifact | role |
| --- | --- |
| `master_live_branch_derivations.tex` | compiled reader surface for current live nodes |
| `file_manifest.md` | required-file manifest and scope check |
| `NODE-C75-SDF-TIMING-SIGN/` | banker SDF sign/timing node |
| `NODE-C77-L68-ASSET-BASE/` | entrant-banker bank-held versus total asset-base node |
| `NODE-C79-BOND-COEFFICIENT/` | long-bond coefficient/sign/name node |
| `NODE-EQ8-C59-CAPITAL-SHOCK/` | investment-shock normalization node |
| `NODE-LIQ-LEVEL-LOG-MEASUREMENT/` | liquidity level/log/measurement node |
| `NODE-C62-CAPITAL-RETURN/` | capital-return timing and scale node |
| `NODE-POST-C96-YAML-BOUNDARY/` | printed Appendix C versus full YAML boundary node |
| `round7_local_check_record.md` | local compile/render/check evidence |
| `round7_close_record.md` | final slice verdict and next frontier |

Each node has:

```text
derivation.tex
source_anchor_card.md
```

## Honest Status

```text
ROUND7_PER_NODE_PACKAGE_COMPILED_AND_LOCAL_CHECKS_PASS
NO_RUNTIME
NO_MODEL_FILE_AUTHORIZATION
NO_SINGLETON_BRANCH_TRUTH
```
