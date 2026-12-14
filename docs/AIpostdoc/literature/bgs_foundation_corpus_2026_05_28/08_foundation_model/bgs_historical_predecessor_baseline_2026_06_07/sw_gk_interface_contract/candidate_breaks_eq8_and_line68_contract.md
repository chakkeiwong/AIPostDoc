# Candidate Breaks: SW Equation 8, BGS Line 64, And BGS Line 68

Date: 2026-06-07

Scope:

```text
known predecessor-to-target breaks and timing hazards that may require controlled candidate worlds later
```

This file records candidate splits. It does not open those candidates and does not edit source code.

## Break Ledger

| break_id | issue | source-faithful branch | code/target-witness branch | required pre-candidate evidence | smallest later diagnostic | current verdict |
| --- | --- | --- | --- | --- | --- | --- |
| `BREAK-EQ8-001` | SW/Pfeifer `.mod` header says the code implementation of SW equation (8) omits a `(1+cbetabar*cgamma)` factor in the investment-shock coefficient | SW paper / Del Negro-Schorfheide note branch includes `(1+cbetabar*cgamma)` in the capital law coefficient | SW executable-witness branch follows Pfeifer `.mod` lines 250-251 and 312-313 without the factor | source anchor `SWDISC-003`; SW `.mod` lines 18-28 and 312-313; BGS YAML lines 45 and 104 include `(1+betabar*gamma)` | static residual comparison of capital law under both branches before any Dynare run | `candidate_split_recorded_no_branch_selected` |
| `BREAK-L64-001` | BGS YAML line 64 writes the banker SDF relation with `rd(-1)`, while BGS C.75/source-alignment notes flag timing as unresolved | source-timing branch follows BGS C.75 and the GK banker-SDF recursion timing before deciding the lag | YAML-faithful branch preserves line 64 exactly with lagged `rd(-1)` | canonical authority `SEQ-BGS-006`; support from BGS shadow-value slice C.75 map and `GKGRAFT-007`; YAML line 64 | static timing/residual comparison only after the banker SDF and rate taxonomy are instantiated in a candidate | `candidate_timing_break_recorded_no_edit` |
| `BREAK-L68-001` | BGS source C.25/C.77 uses bank-held assets for new bankers, while YAML line 68 uses total `k,b` tokens | source-faithful branch uses bank-held quantities `kb(-1)` and `bb(-1)` in the entrant net-worth base | YAML-faithful branch preserves line 68 with total `k(-1)` and `b(-1)` | BGS scaling bundle C.77 section; `GK-BGS-DELTA-006`; YAML line 68; line 66 uses `kb(-1)` and `bb(-1)` for old banks | static residual or isolated runtime comparison only after a predecessor-derived candidate exists | `candidate_split_recorded_no_code_edit` |

## Break Handling Rules

No break is allowed to become an ad hoc patch. A future candidate world must name:

```text
candidate_id
break_id
source branch
target witness branch
reason for branch choice
smallest diagnostic
non-claim boundary
```

The three breaks are independent:

```text
BREAK-EQ8-001 affects total capital accumulation.
BREAK-L64-001 affects banker-SDF timing.
BREAK-L68-001 affects new-bankers' starting net worth quantity base.
```

They should not be bundled into a single "fixed BGS" candidate.

## Why These Are Candidate Breaks, Not Current Fixes

The SW equation (8) issue is a paper/code discrepancy in the closest executable macro witness. The
BGS target witness appears closer to the paper-corrected coefficient, but a candidate cannot be
promoted until the macro-interface and downstream static residual tests are defined.

The BGS line-68 issue is a source/code mismatch in the bank-graft target witness. The source-led
diagnostic favors bank-held quantities, but the local YAML is still an important witness of the
authors' executable specification. A future candidate may need both branches.

The BGS line-64 issue is a timing hazard, not a current bug verdict. The source-led route must first
reconstruct the banker SDF and rate taxonomy; the YAML-faithful route preserves the local target
witness until a controlled candidate diagnostic can compare the alternatives.

## Contract Verdict

```text
EQ8_CAPITAL_LAW_FACTOR_BREAK_RECORDED
LINE64_BANKER_SDF_TIMING_BREAK_RECORDED
LINE68_TOTAL_VERSUS_BANK_HOLDINGS_BREAK_RECORDED
NO_SOURCE_EDIT_OR_YAML_EDIT_AUTHORIZED
NO_SINGLETON_FIXED_BGS_MODEL
CONTROLLED_CANDIDATE_WORLDS_STILL_DEFERRED
```
