# Row-Level Source-Static Candidate Spine Model-Planning Table

Date: 2026-06-08

Block ID:

```text
PDW-011_ROW_LEVEL_SOURCE_STATIC_CANDIDATE_SPINE_MODEL_PLANNING_TABLE
```

## Purpose

This is a model-planning surface, not a model file. It translates the accepted candidate spine,
MS00C3I direct-holdings mini-derivation, and existing interface contracts into row-level planning
units for a future BGS candidate model file.

The table answers:

```text
Which candidate-spine rows are source-static plannable now, which rows must carry explicit branch
flags, and which rows still block model-file readiness?
```

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the source-static candidate spine be represented as a row-level planning table without YAML edits or runtime debugging? |
| baseline/comparator | SW2007/Pfeifer macro study-copy, GK2011/GK2013 bank/QE graft, BGS Appendix C/YAML static witness, static diagnostics, MS00C3I direct-holdings local pass |
| primary criterion | one compact table with row id, source equation/location, YAML witness, state/control timing, branch status, runtime status, and unresolved hazard flags |
| veto diagnostics | creating a `.mod`, editing YAML, silently closing line 64, treating liquidity scaling as solved, using pydsge/OBC semantics as economic evidence |
| explanatory diagnostics | line-64 no-runtime certificate, line-68 source-static diagnostic, direct-holdings mini-derivation, SW-GK interface contracts |
| non-claims | no corrected BGS model, no executable `.mod`, no Dynare/pydsge validation, no empirical replication, no thesis/final PDF claim |

## Skeptical Scope Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | table starts from SW/GK/BGS source substrate and uses YAML only as static witness |
| proxy metric | row count does not certify readiness; unresolved hazard flags drive the verdict |
| missing stop condition | stop at `ROW_TABLE_NOT_MODEL_FILE_READY` if line 64 or liquidity scaling remain unresolved |
| unfair comparison | source-favored and YAML-faithful branches are kept distinct for line 68 |
| hidden assumption | direct holdings are marked closed only for source-static planning, not runtime timing |
| artifact drift | one table only; no new candidate worlds, no `.mod`, no runtime |

Audit verdict:

```text
PLAN_PASSES_FOR_ROW_LEVEL_STATIC_PLANNING_ONLY
```

## Row-Level Planning Table

| row_id | candidate row family | source equation/location | YAML/static witness | timing / state-control note | branch status | runtime status | unresolved hazard flag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `RSP-001` | effective capital services | SW2007/Pfeifer capital services; BGS macro mapping | YAML line 21; flex line 87 | `keff_t = k_{t-1} + cap_t`; predetermined total capital plus utilization | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-002` | investment Euler / Tobin q | SW2007 investment FOC; BGS C.58 | YAML line 23; flex line 89 | forward-looking investment with lag, lead, q, investment shock | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-003` | risky capital return | SW q/return contract; GK2013 capital-return row; BGS return row | YAML line 25; line 58; line 111 | capital return observed at `t+1` in bank FOC; q lag in return row | `SOURCE_STATIC_PLANNABLE_WITH_INTERFACE_NOTE` | `NOT_AUTHORIZED_TO_RUN` | `SW_RK_TO_BGS_RK_INTERFACE_NOTE` |
| `RSP-004` | consumption Euler and household split | SW2007 household block plus BGS saver/hand-to-mouth split | YAML lines 27-32; flex lines 93-98 | forward-looking saver consumption; hand-to-mouth static consumption/labor row | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-005` | household direct capital and bond holdings | GK2013 eq. (23); BGS C.2/C.55-C.56; MS00C3I | YAML lines 33-35 | current household holdings respond to expected excess returns over `rd_t` | `MS00C3I_LOCAL_PASS_SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none for static planning |
| `RSP-006` | resource constraint | SW2007 resource row; BGS C.49 | YAML line 37; flex line 100 | absorption plus utilization resource cost; bank/QE quantities stay outside unless source-authorized | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-007` | production and marginal product | SW2007 production/Firm FOCs; BGS C.60-C.62 | YAML lines 17-19, 38-39; flex lines 80-85, 101-102 | production uses effective capital services, not holder-specific stocks | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-008` | price and wage Phillips curves | SW2007 nominal frictions; BGS C.67-C.68 | YAML lines 41-43 | forward/backward indexed nominal rigidities | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | parameter mapping remains static-only |
| `RSP-009` | capital accumulation / investment shock | BGS C.59; SW/Pfeifer header discrepancy; static diagnostic `BREAK-EQ8-001` | YAML line 45; flex line 104 | lagged capital plus investment plus investment shock | `SOURCE_FAVORED_BRANCH_INCLUDE_(1+BETABAR*GAMMA)` | `NOT_AUTHORIZED_TO_RUN` | `PFEIFER_CODE_DIFFERS_BUT_SOURCE_FAVORED` |
| `RSP-010` | Fisher equation and deposit funding rate | SW/BGS rate taxonomy; BGS C.53-C.54 | YAML lines 47-48 | `rr_t = r_t - E_t pi_{t+1}`; `rd_t = rr_t + u_t` | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-011` | bank incentive/loan-supply row with liquidity relaxation | GK2013 bank IC/FOC rows; BGS C.27/C.31-C.32/C.71; PDW-012 | YAML line 56; leverage line 114 | current bank asset quantities and liquidity support term `(lamb_cbl+NU_CBL)*cbl` | `SOURCE_STATIC_PLANNABLE_WITH_CBL_EXECUTABLE_CONVENTION_FLAG` | `NOT_AUTHORIZED_TO_RUN` | no source-static blocker; executable scaling convention unvalidated |
| `RSP-012` | shadow value of capital assets | GK2013 shadow value; BGS C.35/C.72 | YAML line 58 | forward-looking `omeg(+1)`, `rk(+1)`, current `rd` | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-013` | shadow value of long bonds | GK2013 bond shadow value; BGS C.36/C.73 | YAML line 60 | forward-looking `omeg(+1)`, `rb(+1)`, current `rd` | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-014` | shadow value of net worth | GK2013 net-worth FOC; BGS C.37/C.74 | YAML line 62 | `nu_n` linked to `omeg(+1)` and current `rd` | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-015` | banker SDF / line 64 | GK banker SDF; BGS C.34/C.75; line-64 timing audit; C.75 PDF-layout reinspection | YAML line 64 | current `omeg`; YAML/Euler branch uses negative `rd(-1)`; rendered C.75 branch prints positive `rd(-1)` | `TWO_BRANCH_QUARANTINE_REQUIRED` | `NOT_AUTHORIZED_TO_RUN` | `BLOCK_L64_C75_SIGN_CONFLICT_HARD` |
| `RSP-016` | old-bank net-worth law | BGS C.24/C.76; GK net-worth law; PDW-012 | YAML line 66 | lagged bank-held `kb,bb`, lagged deposit repayment, lagged liquidity return spread `(R-RCBL)/Y*cbl(-1)` | `SOURCE_STATIC_SIGN_AND_ROLE_PASS_WITH_CBL_EXECUTABLE_CONVENTION_FLAG` | `NOT_AUTHORIZED_TO_RUN` | `CBL_LEVEL_VERSUS_GDP_RATIO_EXECUTABLE_CONVENTION_FLAG` |
| `RSP-017A` | new-bankers starting net worth, source-favored branch | BGS C.25/C.77; static line-68 diagnostic | planned branch replacing YAML line 68 tokens with `kb(-1),bb(-1)` | entrant net worth depends on lagged bank-held asset bases | `SOURCE_FAVORED_BRANCH_BGS_CW_A` | `NOT_AUTHORIZED_TO_RUN` | source/code mismatch retained |
| `RSP-017B` | new-bankers starting net worth, YAML-faithful comparator | local YAML static witness | YAML line 68 uses `k(-1),b(-1)` | total assets include household and central-bank holdings through market clearing | `YAML_FAITHFUL_COMPARATOR_NOT_PRIMARY` | `NOT_AUTHORIZED_TO_RUN` | `BREAK_L68_SOURCE_CODE_MISMATCH` |
| `RSP-018` | government budget and tax rule | BGS C.78; GK long-bond fiscal closure | YAML line 72 | long-bond stock and price dynamics, government spending, tax feedback | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-019` | long-bond return | GK2013 long-bond return; BGS C.79 | YAML line 74; spread rows 112-113 | current bond return and lagged bond price | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-020` | capital and bond market clearing with QE quantities | GK2013 eqs. (24)-(25); BGS C.50-C.51/C.82-C.83; MS00C3I | YAML lines 76-77 | total stock equals household share, bank share, and central-bank purchase residual | `MS00C3I_LOCAL_PASS_SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none for static planning |
| `RSP-021` | flexible-price/wage block and output gap | SW2007 flex block; BGS flex rows | YAML lines 79-107 | flex counterpart used for `y_gap = y-yf` | `SOURCE_STATIC_PLANNABLE_WITH_FLEX_BANK_BOUNDARY_NOTE` | `NOT_AUTHORIZED_TO_RUN` | GK bank frictions in flex block not runtime-validated |
| `RSP-022` | excess-return and leverage definitions | GK/BGS bank balance-sheet diagnostics | YAML lines 111-114 | spread definitions and leverage identity | `SOURCE_STATIC_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | none |
| `RSP-023` | growth-rate measurement helper rows | SW/Pfeifer measurement spine; BGS observable mapping | YAML lines 116-120 | differenced macro variables for observables | `STATIC_MEASUREMENT_PLANNABLE` | `NOT_AUTHORIZED_TO_RUN` | no data/likelihood claim |
| `RSP-024` | exogenous macro and financial shocks | SW2007 shocks plus BGS `u`, `lamb_k`, QE, liquidity shocks; BGS C.41/C.81; PDW-012 | YAML lines 122-133 | AR/MA shock processes; `cbl` is source-static plannable as GDP-scaled liquidity process | `SOURCE_STATIC_PLANNABLE_AS_GDP_SCALED_CBL_PROCESS` | `NOT_AUTHORIZED_TO_RUN` | parser/measurement scaling unvalidated |
| `RSP-025` | aggregate QE identity | BGS QE observable construction; PDW-012 | YAML line 136 | `qe_all` sums GDP-scaled QE quantities and `cbl` | `STATIC_MEASUREMENT_MAP_PLANNABLE_WITH_NO_EMPIRICAL_CLAIM` | `NOT_AUTHORIZED_TO_RUN` | no empirical claim |
| `RSP-026` | notional monetary policy rule | SW Taylor rule plus BGS spread/QE extension | YAML line 139 | `rn` is notional policy rule before method constraint; includes spread term | `SOURCE_STATIC_PLANNABLE_WITH_METHOD_BOUNDARY` | `NOT_AUTHORIZED_TO_RUN` | OBC semantics deferred |
| `RSP-027` | QE feedback rules | BGS QE policy rows | YAML lines 140-141 | QE observables respond to shadow-rate gap dynamics | `STATIC_TARGET_WITNESS_ONLY` | `NOT_AUTHORIZED_TO_RUN` | policy/counterfactual runtime deferred |
| `RSP-028` | OBC/ZLB constraint row | method-layer target; GI/Boehl/pydsge deferred | YAML lines 143-144 | constrained `r` equals `rn` in static witness; runtime semantics not inferred | `METHOD_LAYER_DEFERRED` | `NOT_AUTHORIZED_TO_RUN` | `BLOCK_METHOD_OBC_HARD` |
| `RSP-029` | observable equations | BGS empirical target; SW measurement spine plus BGS additions | YAML lines 146-157 | macro observables plus FFR, QE, CBL, and spread observables | `STATIC_MEASUREMENT_PLANNABLE_ONLY` | `NOT_AUTHORIZED_TO_RUN` | no data/likelihood/posterior claim |

## Readiness Ledger

| category | rows | status |
| --- | --- | --- |
| source-static plannable without active branch | `RSP-001`-`RSP-008`, `RSP-010`, `RSP-012`-`RSP-014`, `RSP-018`-`RSP-024`, `RSP-029` | enough for future row-by-row model planning |
| source-favored branch selected, comparator retained | `RSP-009`, `RSP-017A/B` | enough for model planning only if branch flags stay visible |
| source-static plannable after MS00C3I | `RSP-005`, `RSP-020` | household/direct holdings blocker closed for static planning |
| unresolved hard blocker | `RSP-015` | line 64 must carry `L64-A_CODE_EULER_NEGATIVE_RD_LAG` and `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; not model-file-ready as a clean row |
| executable convention flag | `RSP-011`, `RSP-016`, `RSP-024`, `RSP-025` | PDW-012 gives source-static liquidity pass; exact level/GDP-ratio parser scaling remains unvalidated |
| method/runtime blocker | `RSP-028` | OBC/ZLB semantics deferred until economic rows are fixed |

## Binary Verdict

```text
ROW_TABLE_UPDATED_AFTER_PDW012_STATIC_PLANNING_PASS
MODEL_FILE_NOT_READY_DUE_TO_L64_METHOD_RUNTIME_AND_CBL_EXECUTABLE_CONVENTION_FLAGS
```

Reason:

```text
The candidate spine can now be inspected row by row without starting from pydsge or inventing new
candidate worlds. After PDW-012, liquidity `cbl` no longer blocks source-static row planning, but it
must carry an executable/code-convention flag. A clean model-file plan still cannot be certified
 because line 64 remains unresolved after PDF-layout reinspection and the OBC/runtime layer is
 deliberately deferred.
```

## Next Smallest Action

The next block should close the highest-impact remaining source blocker without runtime:

```text
SOURCE_STATIC_MODEL_FILE_READINESS_GATE
```

Definition of done:

```text
classify whether the current row table can support a no-run model-file plan, with line 64 and OBC
runtime carried as explicit blocking flags.
```

Line 64 remains a separate harder source/PDF-layout issue and should not be "fixed" by intuition.

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
```
