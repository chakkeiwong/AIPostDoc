# BGS D62 Wage/PAC Source-First Repair Plan

Date: 2026-06-22

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
```

Parent phase: D61 partial close. D61 repaired active `phi_y` under source
support but left `LEV`, `lamb_cbl`, `pac`, and active `theta` unresolved.

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d62_wage_pac_source_first_repair_2026_06_22/
```

## Endpoint

Work backward from the final BGS code/report gates. D62 should either:

A. produce a package-local candidate that passes the finite/PD mode/covariance
gate for the D61 remaining wage/PAC fronts and documents why it is
source/code/math justified; or

B. produce a D62 phase report proving that the remaining wage/PAC fronts are
blocked by exact source/code/math ambiguities that require a senior-PI decision.

Do not call B overall project completion. Overall final code/doc completion
still requires final runnable code, finite/PD or justified alternative gate,
bounded mechanics diagnostic, parameter/observable/data mapping, and a
senior-PI-readable report.

## Starting Evidence

| item | evidence |
| --- | --- |
| D61 positive repair | `d61c_phiy_active_sbri_rw_rzfix` passes finite/PD with active `phi_y` |
| D61 wage-front blocker | active `LEV` and active `lamb_cbl` migrate to full `zeta_w` Hessian row under source `rho_w/rho_z` |
| D61 PAC blocker | active `pac` collapses to lower bound and full `pac` row under source support |
| BGS wage source | YAML wage Phillips curve line 43; `zeta_w=0.7` calibration line 253; prior `[beta,0.5,0.1]` line 325 |
| SW predecessor source | Pfeifer/SW wage block maps to BGS wage curve; `cprobw` maps to BGS `zeta_w` |
| BGS PAC source | YAML household asset holding/PAC rows lines 33-35; no SW counterpart |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can source/predecessor inspection justify a wage-stickiness or PAC support/model repair that moves D61 remaining fronts toward final code/doc gates? |
| exact baseline/comparator | D61 best positive `d61c_phiy_active_sbri_rw_rzfix` and D61 failing `d61c_lev_sb_phiy_rw_rzfix`, `d61c_lcbl_sb_phiy_rw_rzfix`, `d61b_pac_sb_rirb2_phiy_rwfix` |
| primary pass criterion | PASS only if a package-local variant has source/code/math rationale and finite/PD covariance for the tested front; otherwise classify exact remaining blocker |
| veto diagnostics | no source/code/math rationale before runtime; source YAML/data/model edit; unbounded posterior/MCMC; blind row-freeze cascade; final truth claim before final gates |
| explanatory diagnostics | Hessian row/column localization, mode values, margin diagnostics, predecessor-code comparison, derivation notes |
| not concluded if pass | no posterior validity, convergence, pydsge-Dynare equivalence, shock/counterfactual readiness, branch truth, or final BGS model unless final gates separately pass |
| preserving artifacts | D62 package with source witnesses, hypothesis node cards, scripts/logs, runtime diagnostics if any, gap ledger, phase result, senior-PI readout |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D62 inherits D61 best positive and named failing variants, not old generic candidates |
| proxy metric treated as final proof | PASS_WITH_LIMITS: finite/PD is only a front repair gate, not posterior/final-model proof |
| missing stop conditions | PASS: stop on no source rationale, source edits, blind cascade, unbounded runtime, or genuine PI boundary |
| unfair comparison | PASS: each variant must be compared to the specific D61 failing front it modifies |
| hidden assumptions | PASS_WITH_RISK: BGS YAML is a witness, not an oracle; SW predecessor code is a strong macro-backbone witness but cannot solve PAC |
| environment mismatch | PASS_WITH_RISK: Dynare/Octave diagnostics are package-local and bounded; pydsge equivalence remains out of scope |
| artifact would not answer question | PASS: source notes and node cards must state the exact equation/support delta before any runtime |

Verdict:

```text
PASS_TO_EXECUTE_D62_AFTER_PACKAGE_SCAFFOLD_EXISTS
```

## Fronts

| front | objective | required first action | runtime allowed only if |
| --- | --- | --- | --- |
| D62-W | inspect wage-block `zeta_w` source/predecessor support | compare BGS wage curve and `zeta_w` calibration/prior to SW2007/Pfeifer wage block and parameterization | a node card justifies fixed-source `zeta_w`, transformed support, prior correction, or no-change classification |
| D62-P | inspect PAC/direct household holdings | compare BGS PAC equations to GK/BGS portfolio-adjustment material and local foundation notes | a node card justifies PAC support/model handling or records a source ambiguity requiring PI decision |
| D62-T | keep active `theta` boundary honest | carry D60/D61 admissibility inequality; do not activate theta unless a transformed/admissible support is explicitly justified | a node card defines the admissible parameterization and why it is source-consistent |

## Execution Ladder

| step | action | close condition |
| --- | --- | --- |
| D62-A | create package, ledgers, source witness table, and master-program row | files exist and preserve D61 nonclaims |
| D62-B | source/code inspection for wage block | wage source note and node decision written |
| D62-C | source/code inspection for PAC block | PAC source note and node decision written |
| D62-D | build package-local variants only for approved source-backed nodes | manifests and declared diffs written |
| D62-E | run bounded parser/mode/covariance diagnostics | pass/fail and row localization recorded |
| D62-F | merge evidence, update gap ledger, write senior-PI readout | final D62 close is phase-level only unless final gates pass |

## Allowed

- package-local copies/variants/scripts;
- source/code/math inspection;
- bounded Dynare diagnostics;
- source-backed node cards;
- Claude read-only review if useful;
- phase result, gap ledger, and senior-PI readout.

## Forbidden

- source YAML/data/model edits;
- branch deletion or demotion;
- external disclosure;
- unbounded posterior/MCMC;
- shock extraction/counterfactuals;
- final BGS truth claims unless final gates pass;
- blind optimizer or row-freeze branching without source/code repair rationale.
