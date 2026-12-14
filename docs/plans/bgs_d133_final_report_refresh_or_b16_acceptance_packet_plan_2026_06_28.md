# BGS D133 Final Report Refresh Or B16 Acceptance Packet Plan

Date: 2026-06-28

## Objective

D133 decides how the D132 B16-with-limits long-replicate result changes the
previous D127/D130 restricted endpoint. It must produce a senior-PI-readable
acceptance packet or refreshed final report that is honest about what D132
improves and what remains blocked.

The endpoint is one of:

```text
D133_FINAL_REPORT_REFRESHED_AROUND_B16_WITH_LIMITS
D133_RETAIN_D125_D127_RESTRICTED_ENDPOINT_WITH_D132_SUPPORT
D133_BLOCKED_PENDING_FINAL_CODE_DOC_GATE_REPAIR
```

## Entry Conditions

- D125 validated the restricted fixed-low-`lamb_cbl` endpoint with two
  independent `64 x 8192` thread-limited replicates.
- D127/D128/D130 produced and validated the earlier restricted final report
  and senior-PI packet.
- D131 found no ordinary source-backed active `lamb_cbl` repair and preserved
  no-CBL as robustness-only.
- D132 completed two independent B16 `64 x 12288` long replicates and closed
  with:

```text
D132_B16_FULL_SHOCK_REPORT_CANDIDATE_WITH_LIMITS
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Should the current final BGS report be refreshed to center B16 as the strongest current report candidate, or should D125/D127 remain the main endpoint with D132 as supporting evidence? |
| baseline/comparator | D127/D130 restricted endpoint and D132 B16 gate result |
| primary criterion | A senior-PI-readable report/packet exists that maps code/artifact paths, posterior-diagnostic evidence, candidate status, blockers, and nonclaims without overstating D132 |
| veto diagnostics | treating D132 as posterior convergence; treating B16 as active-`lamb_cbl` repair or full Section 5 truth; hiding D125/D127 fallback; missing runnable artifact paths; no final claim gate table; no package validation |
| explanatory diagnostics | D132-vs-D125 diagnostic table, B16 lineage from D115/D117/D132, active-CBL five-object blocker summary, D131 no-CBL robustness summary |
| not concluded | unique BGS truth, active `lamb_cbl` repair, full-54/full Section 5 truth, posterior moments/economic interpretation, shock extraction, counterfactual readiness, QE/CBL headline replication |
| artifact | D133 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d133_final_report_refresh_or_b16_acceptance_packet_2026_06_28/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: compare against D127/D130 restricted endpoint, not against failed old short-chain diagnostics |
| proxy metric drift | PASS: D132 tau-reportable diagnostics nominate a report candidate with limits; they do not prove convergence or economic truth |
| missing stop conditions | PASS: stop/repair if final report lacks code paths, claim gates, nonclaims, or package validation |
| unfair comparison | PASS: D125 and D132 both use repaired long-replicate diagnostics, but D132 has longer B16 runs and still stricter nonclaims |
| hidden assumption | PASS: B16 is a stronger current report candidate only if the report explains active-CBL and full-54 limits |
| stale context | PASS: live D132 close record and D127/D130/D131 inputs are explicit entry conditions |
| artifact irrelevance | PASS: required artifacts must directly answer senior-PI final code/doc readability and claim-boundary questions |

Audit verdict:

```text
D133_PLAN_AUDIT_PASS_FINAL_REPORT_REFRESH_GATE
```

## Work Order

1. Create the D133 package and artifact manifest.
2. Write a final claim gate table comparing D125/D127 restricted and D132 B16.
3. Write a current code/artifact path table with runnable YAML/HDF/report paths.
4. Draft a senior-PI-readable B16 acceptance packet or refreshed final report.
5. Validate that all referenced artifacts exist and that nonclaims are present.
6. If the refreshed report is materially better, nominate it as the current
   final report candidate with limits. Otherwise retain D127/D130 and attach
   D132 as supporting evidence.

## Allowed

- Package-local Markdown/TeX/PDF report artifacts.
- Package-local validation scripts.
- Reading D125/D127/D130/D131/D132 artifacts.
- Bounded compile/check commands if a PDF is produced.

## Forbidden

- Source YAML/data/model edits.
- New sampler, posterior, shock, or counterfactual runtime.
- Branch deletion.
- Unbounded MCMC.
- Active `lamb_cbl`, full Section 5, posterior convergence, shock,
  counterfactual, QE/CBL headline, or unique-truth claims.
- Calling D133 overall project completion unless final code and final document
  gates are explicitly validated.

## Closure Rule

D133 closes only when the final report/acceptance packet and validation record
exist. It may nominate a current final report candidate with limits, but it
must not mark the overall BGS project complete unless the final code/doc gates
are separately and explicitly passed.
