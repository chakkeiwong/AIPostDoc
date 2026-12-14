# BGS D64 Remaining Active Support Debug Plan

Date: 2026-06-22

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
```

Parent phase: D63 bounded-mechanics candidate.

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d64_remaining_active_support_debug_2026_06_22/
```

## Objective

Continue the long D61 debugging goal after D63. Work backward from final code
and final report gates by pursuing the remaining active `lamb_cbl`, active
`pac`, and active `theta` fronts until either:

1. a better package-local finite/PD code candidate plus senior-PI-readable
   report is produced; or
2. every remaining front has a source/code/math-backed blocker that does not
   require more blind optimizer branching.

D64 must not stop because one runtime variant succeeds or fails. It should
continue across the remaining fronts until the phase close is informative for
the final report.

## Starting Evidence

The D63 candidate:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod
```

passes bounded Dynare mechanics with:

```text
x2 finite: 1720/1720
logpo2 finite: 40/40
```

It estimates active `phi_y` and active `LEV`, and fixes:

```text
lamb_cbl=2, pac=1, theta=0.95, zeta_w=0.7, rho_i=0.5, rho_w=0.7, rho_z=0.7
```

Remaining D63 blockers:

- active `lamb_cbl`: lower-bound/full-row Hessian failure;
- active `pac`: lower-bound/full-row Hessian failure;
- active `theta`: admissibility-boundary failure unless support is derived;
- pydsge-Dynare equivalence: not certified;
- posterior validity/convergence: not established.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the remaining active `lamb_cbl`, `pac`, or `theta` dimensions be legitimately repaired with source/code/math-backed support changes, or should the D63 restricted candidate be reported as the best current debugged family? |
| exact baseline/comparator | D63 source-calibrated bounded-mechanics candidate and D62/D61 active-front failures |
| primary pass criterion | A package-local variant that improves the D63 active/fixed frontier and passes parser plus finite/PD mode/covariance, or a source-backed block explaining why an active dimension should remain fixed/restricted |
| veto diagnostics | source YAML/data/model edits; blind optimizer branching before source rationale; unbounded posterior/MCMC; shock/counterfactual runs; final BGS truth claims; declaring overall completion from a phase report |
| explanatory diagnostics | source calibration/prior/posterior split; active parameter mode value; lower-bound proximity; Hessian row/column localization; banker admissibility margins; parser/runtime logs |
| not concluded if pass | posterior validity, convergence, pydsge-Dynare equivalence, shock/counterfactual readiness, QE headline, or unique final BGS truth |
| preserving artifact | D64 package with source notes, node cards, variant scripts, manifests, runtime diagnostics, phase result, gap ledger, and senior-PI readout |

## Skeptical Plan Audit

| risk | verdict |
| --- | --- |
| wrong baseline | PASS: D64 starts from D63, the current best bounded-mechanics candidate, and cites D61/D62 failures only as diagnostics |
| proxy metric as promotion criterion | PASS_WITH_LIMITS: finite/PD mode is a code-candidate gate only; posterior validity remains out of scope |
| missing stop condition | PASS: stop only when all active fronts are repaired or source-backed blocked, or when a genuine senior-PI intervention boundary is reached |
| unfair comparison | PASS: each variant compares against D63 and the corresponding D61/D62 active-front failure |
| hidden assumptions | PASS_WITH_RISK: BGS source has both calibration values and estimation priors; D64 records this role split before runtime |
| stale context | PASS: D63/D62/D61 artifacts were inspected before this plan |
| environment mismatch | PASS_WITH_LIMITS: Dynare-side debug only; equivalence remains a non-certificate unless separately refreshed |
| artifacts would not answer question | PASS: source notes plus bounded mode/covariance diagnostics directly decide whether remaining fronts can be advanced |

Verdict:

```text
PASS_TO_EXECUTE_D64_SOURCE_BACKED_REMAINING_ACTIVE_SUPPORT_DEBUG
```

## Source-First Debug Ladder

| step | action | close condition |
| --- | --- | --- |
| D64-A | inspect source/code/math evidence for `lamb_cbl`, `pac`, and `theta` | source inspection note identifies admissible hypotheses and forbidden branches |
| D64-B | create package-local variants only for source-backed hypotheses | scripts/manifests preserve all edits and hashes |
| D64-C | run bounded parser and Dynare mode/covariance diagnostics | each variant has stage summary and mode/Hessian inspection if applicable |
| D64-D | continue across all fronts, not stopping after the first isolated result | every front has repaired/blocked status |
| D64-E | write phase result, updated gap ledger, and senior-PI readout | final-code/doc gates updated without overall-completion overclaim |

## Candidate Hypotheses

| node | hypothesis | source basis | runtime allowed? |
| --- | --- | --- | --- |
| D64-LCBL-LOW | `lamb_cbl` active failure may be a support issue because the paper reports posterior mass near zero and the Dynare row has lower bound `0.1` | BGS paper Table 2: posterior mean `0.149`, 5 percent `0.000`; YAML prior `gamma,3,3` and calibration `lamb_cbl=2` | yes, only package-local lower-bound/support probes |
| D64-PAC-LOW | `pac` active failure may be a weak-identification/support issue because paper Table 2 reports a posterior interval near zero despite source calibration `pac=1` | BGS paper Table 2: posterior mean `0.572`, 5 percent `0.027`, 95 percent `0.152` as extracted text; YAML prior `gamma,2,4`, calibration `pac=1` | yes, only bounded support probes and source-fixed restriction comparison |
| D64-THETA-ADM | `theta` must respect banker-admissibility margins; direct active estimation can cross the admissible cap | D61 admissibility note: source `theta=0.95` is below cap, active D60 theta crossed cap and made `N_N`/`OM_den` negative | yes, only transformed/upper-bound probes if implemented package-locally; otherwise block |

## Allowed

- package-local copies/variants/scripts;
- bounded Dynare parser and mode/covariance diagnostics;
- source/code/math inspection;
- node cards and progress ledger;
- read-only Claude review if useful;
- final D64 report and updated senior-PI readout.

## Forbidden

- source YAML/data/model edits;
- branch deletion/demotion;
- external disclosure;
- unbounded posterior/MCMC;
- shock extraction/counterfactuals;
- final BGS truth claims unless final gates pass;
- blind optimizer branching without source/code/math rationale;
- treating a resolved-or-blocked phase report as overall goal completion.

## Closure Rule

At close, produce either:

```text
A. improved final code/doc candidate if gates pass; or
B. D64 phase report with exact remaining source-backed blockers and next nodes.
```

Do not call B overall goal achieved.
