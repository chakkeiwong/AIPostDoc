# MS00C3F Static Residual Diagnostic Execution Plan

Date: 2026-06-07

## Question

Given the reviewed candidate-world registry, what can source/static diagnostics say about:

```text
BREAK-EQ8-001  SW equation (8) capital-law factor
BREAK-L64-001  BGS/YAML line-64 banker-SDF timing
BREAK-L68-001  BGS/YAML line-68 new-bankers holdings base
```

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | compare only reviewed `BGS-CW-A` and `BGS-CW-B`, not old Stopguard300 branches |
| proxy metrics | static source residuals can nominate or veto branches, but cannot prove correctness, determinacy, likelihood, posterior, or runtime validity |
| missing stop condition | stop before `.mod`, YAML edit, Dynare, pydsge, empirical, posterior, or PDF/thesis work |
| unfair comparison | apply the same source-anchor table to both branches |
| hidden assumptions | line-64 timing may not be resolvable statically; preserve unresolved wording |
| stale context | uses accepted SW study-copy, accepted GK graft, accepted interface contract, accepted candidate registry, BGS source extract, SW `.mod`, and BGS YAML |
| artifact answerability | outputs directly answer which branch is source-static favored, code-static favored, unresolved, or blocked |

Audit verdict:

```text
PLAN_PASSES_FOR_NO_RUNTIME_STATIC_DIAGNOSTICS_ONLY
```

## Evidence Contract

| field | value |
| --- | --- |
| scientific question | Which of the reviewed source-faithful and code/YAML-faithful branches is better supported by source-static evidence for each named break? |
| baseline/comparator | `BGS-CW-A` source-faithful branch versus `BGS-CW-B` code/YAML-faithful branch |
| primary criterion | source-static alignment with exact source equations and code/YAML witnesses |
| veto diagnostics | candidate branch omits a named break; branch edits YAML or creates `.mod`; runtime command is run; line-64 timing is falsely resolved by intuition |
| explanatory diagnostics | direct source text, existing derivation slices, YAML row comparison, SW `.mod` header/body comparison |
| what will not be concluded | no singleton BGS model, no corrected BGS model, no executable `.mod`, no Dynare/pydsge validation, no empirical replication, no thesis/PDF progress |
| result artifact | `static_residual_result_summary.md` and per-diagnostic files in this directory |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| `BGS-CW-A` and `BGS-CW-B` only | reviewed candidate-world registry | avoids branch explosion and respects accepted review | mixed branch may be needed later | record `BGS-CW-C` as blocked until A/B reviewed | reviewed default |
| no symbolic/runtime script | user strategy and runtime deferment certificate | source-static question can be answered from inspected artifacts | may miss parser normalization effects | state runtime non-claim and later plan boundary | reviewed default |
| line-64 unresolved unless source timing is explicit | accepted registry review | prevents invented timing repair | may under-answer the branch | create a separate derivation need if unresolved | reviewed default |
| BGS YAML as target witness | predecessor plan and accepted reviews | local code witness matters but is not truth | could overrule source by convenience | split source-faithful vs YAML-faithful branches | reviewed default |

## Execution Commands

Commands used for source inspection are limited to:

```text
sed/nl/rg/find/git diff
```

No model, parser, solver, simulator, estimation, or PDF command is authorized.

## Stop Conditions

Stop and record a blocker if:

- source anchors for a diagnostic cannot be found;
- the diagnostic would require running pydsge/Dynare;
- resolving line-64 would require guessing timing semantics not present in source;
- any result would imply a corrected/singleton BGS model.

## Plan Verdict

```text
MS00C3F_STATIC_RESIDUAL_DIAGNOSTIC_EXECUTION_PLAN_CREATED
READY_FOR_SOURCE_STATIC_DIAGNOSTIC_PASS
NO_RUNTIME_AUTHORIZED
```

