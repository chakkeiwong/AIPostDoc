# Static Residual Diagnostic Plan

Date: 2026-06-07

Scope:

```text
plan only; no execution in this block
```

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | diagnostics compare candidate branches against predecessor-derived equations, not old Stopguard300 candidates |
| proxy metrics | static residuals can nominate or veto branch consistency; they cannot prove correctness or runtime readiness |
| missing stop condition | stop before `.mod` generation, pydsge/Dynare runtime, empirical replication, or PDF claims |
| unfair comparison | Candidate A and Candidate B must be tested under the same static equations and normalization |
| hidden assumptions | line-64 timing may require additional source derivation before residual equations are meaningful |
| artifacts answer question | planned diagnostics isolate SW eq. (8), line 64, and line 68 breaks |

Audit verdict:

```text
PLAN_CREATED_NOT_EXECUTED
STATIC_RESIDUALS_ARE_DIAGNOSTIC_ONLY
```

## Planned Diagnostics

| diagnostic_id | break tested | candidate branches | required equations | pass/fail role |
| --- | --- | --- | --- | --- |
| `STATIC-DIAG-001` | `BREAK-EQ8-001` | `BGS-CW-A` versus `BGS-CW-B` | SW eq. (8), SW `.mod` lines 312-313, BGS YAML lines 45 and 104 | identify which capital-law coefficient aligns with BGS target equations |
| `STATIC-DIAG-002` | `BREAK-L64-001` | source-timing versus YAML-timing | BGS C.75, GK banker SDF recursion, YAML line 64 | determine whether static timing can be resolved without runtime semantics |
| `STATIC-DIAG-003` | `BREAK-L68-001` | bank-held versus total holdings entrant base | BGS C.25/C.77, YAML line 66, YAML line 68, market-clearing lines 76-77 | isolate whether line 68 should use `kb,bb` or `k,b` in a source-faithful branch |
| `STATIC-DIAG-004` | interaction check | one-break mixed candidates | same equations as above | identify whether a single break or interaction drives inconsistency |

## Review-Carried Constraints

The accepted registry review requires two constraints to survive into any execution plan:

```text
mixed-break candidates remain blocked until BGS-CW-A and BGS-CW-B static diagnostics are reviewed
BREAK-L64-001 timing remains unresolved and may require additional source derivation before static residuals are meaningful
```

## Execution Boundary

This plan must be converted into a separate execution plan before any script, symbolic diagnostic,
`.mod`, pydsge, Dynare, or runtime command is run.

## Diagnostic Verdict

```text
STATIC_RESIDUAL_DIAGNOSTIC_PLAN_CREATED_NOT_EXECUTED
NO_BRANCH_PROMOTED
NO_RUNTIME_AUTHORIZED
```
