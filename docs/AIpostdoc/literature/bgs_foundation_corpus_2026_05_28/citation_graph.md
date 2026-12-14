# Citation Graph Scaffold

Date: 2026-05-28
Status: `SCAFFOLD_ONLY_NOT_CITATION_CLOSURE`

This file is a scaffold created during MS00A. It does not pass the
`citation_closure_gate`. MS00B must inspect the papers and fill row-level include, skip, and
blocker reasons.

## Bounded Closure Rule

- depth 0: BGS primary paper plus replication/code source witnesses;
- depth 1: papers BGS explicitly cites for model spine, solution/inference method, ZLB/OBC, QE,
  financial intermediaries, nominal rigidities, and bond/QE implementation;
- depth 2: only papers repeatedly cited by depth-1 candidates as necessary for primitives,
  derivations, or executable baseline code;
- cap: 20-30 total papers unless the PI expands scope;
- every skipped citation must get a row-level reason in MS00B.

## Depth 0

| source_id | relationship | local status |
| --- | --- | --- |
| `BGS_PRIMARY_PAPER` | benchmark seed | local PDF registered |
| `BGS_MODEL_YAML` | BGS model/code witness | local code registered |
| `BGS_EST_DATA` | BGS data witness | local data registered |
| `BGS_PROJECTLIB_README` | replication source description | local source registered |
| `BGS_PROJECTLIB_ESTIMATION_SCRIPT` | replication script witness | public raw script downloaded |

## Depth 1 Candidate Foundation Families

| source_id | relationship to BGS | local status | MS00B action |
| --- | --- | --- | --- |
| `SW2007_ECBWP722` | BGS says model combines Smets-Wouters medium-scale DSGE elements | public PDF downloaded | inspect spine and references |
| `GK2011_NBER_W15275` | unconventional monetary policy / financial intermediary foundation | public PDF downloaded | inspect model primitives and relation to GK2013/BGS |
| `GK2013_IJCB_QE123` | closest QE framework cited by BGS | public PDF downloaded | inspect model spine and QE implementation |
| `GI2015_OCCBIN` | OBC/ZLB method comparator | public PDF downloaded | inspect solution method and code availability |
| `BOEHL_STROBEL_2020_ZLB` | BGS nonlinear Bayesian/ZLB method lineage | public PDF downloaded | inspect inference/solution method |
| `BOEHL_2021_OBC` | BGS OBC computation method lineage | public PDF downloaded | inspect solution method |

## Depth 2 Closure Seeds

| source_id | relationship | local status | MS00B action |
| --- | --- | --- | --- |
| `CEE2005_NOMINAL_RIGIDITIES` | nominal rigidities and DSGE mechanism source | public PDF downloaded | inspect if needed for SW/BGS derivations |
| `BGG1999_FINANCIAL_ACCELERATOR` | financial accelerator lineage | public PDF downloaded; text extract weak | inspect PDF or better text source |
| `CW2010_CREDIT_SPREADS` | credit-spread monetary policy comparator | public PDF downloaded | inspect if relevant |
| `CCF2012_LSAP` | large-scale asset purchases comparator | public PDF downloaded | inspect if relevant |
| `CFP2017_TARGET_LONG_RATES` | long-rate targeting / QE comparator | public PDF downloaded | inspect if relevant |
| `DNEFK_GREAT_ESCAPE` | liquidity facilities / ZLB comparator | public PDF downloaded | inspect if relevant |
| `SIMS_WU_2019_TOOLKIT` | central bank asset-purchase toolkit/QE comparator | public PDF downloaded | inspect if relevant |
| `WOODFORD1998_PUBLIC_DEBT_PRICE_LEVEL` | long-bond/public debt reference used by BGS appendix | public PDF downloaded | inspect if needed for bond construction |

## Code/Executable Alignment Seeds

| source_id | relationship | local status | MS00F action |
| --- | --- | --- | --- |
| `DYNARE_OCCBIN_EXAMPLE_MOD` | Dynare OccBin executable example | public `.mod` downloaded | inspect later; do not run in MS00A |
| `OCCBIN_TOOLKIT_PAGE` | OccBin code/source availability page | HTML access record | inspect later; no zip downloaded |
| `BGS_PROJECTLIB_ESTIMATION_SCRIPT` | BGS/pydsge estimation script witness | raw script downloaded | inspect later; do not run |

## Explicit Non-Closure

This scaffold does not decide which papers are included, excluded, or read. It only records the
durable local corpus state that MS00B can inspect.
