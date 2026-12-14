# BGS D429 Final Replication Gap-Closure Master Program

Date: 2026-07-05 HKT

Status: `COMPLETE_BLOCKER_CERTIFIED_RESTRICTED_SUBMISSION_NOT_FINAL_BGS_REPLICATION`

Supervisor/executor: Codex.

Reviewer: Claude Opus, max effort, read-only reviewer only. If Claude is not
available after the review-gate probe, replace the material review with a fresh
Codex hostile review and record `CLAUDE_UNAVAILABLE_REVIEW_REPLACED_BY_CODEX`.

Review status, 2026-07-05: the formal Claude review-gate command could not
start because escalation approval timed out twice. A narrower direct Claude
worker probe using the project wrapper started but did not return `OK` within
the 90-second probe window and was interrupted. Therefore this launch uses the
documented fallback:

```text
CLAUDE_UNAVAILABLE_REVIEW_REPLACED_BY_CODEX
```

This fallback is weaker than Claude review. It authorizes only Phase 0
documentation/inspection launch and does not authorize runtime, source edits,
model-file edits, posterior/MCMC, publication, or final scientific claims.

Completion status, 2026-07-05: Phases 00--10 have been executed. The program
does not end in `FINAL_BGS_REPLICATION_PACKAGE_PASS`. It ends in a
blocker-certified restricted submission state: the retained restricted
active-lambda reconstruction is documented and rebuilt, while publication-grade
posterior convergence, clean synthetic known-truth recovery, exact structural
OBC/effect-size validation, and same-object Appendix I--L replication remain
explicit nonclaims/blockers.

## Program Objective

Close the gap between the D428 restricted committee-submission report and a
stronger final BGS replication package. The final endpoint is not another
artifact pile. It is a coherent scientific package with final code, final
surface decision, pydsge-Dynare matching evidence or noncertificate, posterior
and synthetic evidence, Appendix I--L route verdicts, published-results
dossier, and a final report that a committee can audit.

## Endpoint Definition

The program can end in one of two honest states:

1. `FINAL_BGS_REPLICATION_PACKAGE_PASS`: final code and final report gates pass.
2. `FINAL_BGS_REPLICATION_PACKAGE_BLOCKED_WITH_CERTIFICATES`: every remaining
   path has a true blocker certificate that names the missing source evidence,
   scientific object, runtime protocol, or senior-PI target decision.

Do not call a restricted report pass an overall final-BGS pass.

## Phase Index

| Phase | Name | Subplan | Required result |
| --- | --- | --- | --- |
| 0 | final target contract | `docs/plans/bgs_d429_phase_00_final_target_contract_subplan_2026_07_05.md` | target contract and phase-0 result |
| 1 | code evidence freeze | `docs/plans/bgs_d429_phase_01_code_evidence_freeze_subplan_2026_07_05.md` | code package inventory and git-tracking decision |
| 2 | final surface authority | `docs/plans/bgs_d429_phase_02_final_surface_authority_subplan_2026_07_05.md` | final-surface decision matrix |
| 3 | pydsge-Dynare final matching | `docs/plans/bgs_d429_phase_03_pydsge_dynare_matching_subplan_2026_07_05.md` | matching certificate or noncertificate |
| 4 | posterior and ridge resolution | `docs/plans/bgs_d429_phase_04_posterior_ridge_resolution_subplan_2026_07_05.md` | convergence evidence or nonidentification certificate |
| 5 | synthetic recovery | `docs/plans/bgs_d429_phase_05_synthetic_recovery_subplan_2026_07_05.md` | known-truth recovery certificate or blocker |
| 6 | Appendix I--L routes | `docs/plans/bgs_d429_phase_06_appendix_i_l_routes_subplan_2026_07_05.md` | four route verdicts |
| 7 | published-results dossier | `docs/plans/bgs_d429_phase_07_published_results_dossier_subplan_2026_07_05.md` | result-by-result replication table |
| 8 | OBC/effect-size treatment | `docs/plans/bgs_d429_phase_08_obc_effect_size_treatment_subplan_2026_07_05.md` | accepted approximation, exact pass, or no-go certificate |
| 9 | final report rewrite | `docs/plans/bgs_d429_phase_09_final_report_rewrite_subplan_2026_07_05.md` | compiled final report draft |
| 10 | hostile review and final audit | `docs/plans/bgs_d429_phase_10_hostile_review_final_audit_subplan_2026_07_05.md` | final pass/blocker verdict |

## Global Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the current restricted BGS reconstruction be upgraded into a final BGS replication package, or must it close as a documented blocker package? |
| Baseline/comparator | D428 restricted active-lambda forensic submission package, current pydsge package-local variants, current Dynare bridge artifacts, official RES paper and appendix, public author code/output. |
| Primary pass criterion | Final code and report gates pass for the selected target, or every remaining lane has a true blocker certificate. |
| Veto diagnostics | Unsupported final-BGS claim; OBC exactness overclaim; posterior convergence overclaim; pydsge-Dynare mismatch hidden; appendix I--L route treated as replicated without same-object evidence; PDF/report not rebuilt after substantive change. |
| Explanatory diagnostics | Short smoke tests, local likelihood probes, profile geometry scans, phrase scans, render checks, and Claude review comments. |
| Not concluded by planning | No final model, no posterior convergence, no published-paper replication, no paper-error accusation, no runtime permission, no source edit permission. |
| Artifacts | Phase subplans/results, visible execution ledger, compact Claude review bundles, package-local code inventories, final report/PDF/text extract. |

## Global Execution Rules

- Before each phase, read the phase subplan and restate its evidence contract.
- Each phase must have a result or blocker record before the next phase starts.
- Each phase result must draft or refresh the next phase subplan.
- If the PI asks for status, what stopped, why a phase is incomplete, or
  whether the plan is finished, answer briefly and then continue the current
  safe frontier unless the PI explicitly says to pause, stop, or switch tasks.
- Material subplans and final decisions require Claude read-only review through
  `claude_review_gate.sh` when available.
- Do not send whole files to Claude. Use compact bundles with objectives,
  artifact paths, excerpts, and precise review questions.
- If Claude probe fails, record reviewer unavailability and run a fresh Codex
  hostile review instead.
- If Claude says `REVISE`, patch the subplan/result and rerun focused checks.
  Stop after five review rounds for the same blocker.
- Do not stop merely because a local phase passes if a safe next phase remains.
- Do not cross runtime, package-install, source-edit, private-network, broad
  clone, destructive git, publication, or final scientific-claim boundaries
  without explicit approval or an already reviewed authorization in the active
  subplan.

## Approval Boundaries To Request Up Front

For smooth execution the supervisor should request or confirm:

1. Claude review-gate execution with
   `bash /home/chakwong/python/claudecodex/scripts/claude_review_gate.sh`
   using `--model opus --effort max`.
2. Package-local read-only/source-inspection commands.
3. Package-local bounded pydsge/Dynare diagnostics for later runtime phases.
4. Git index operations if the PI wants final evidence artifacts added to git.
5. Any web/source search or downloads if a phase needs new public source
   evidence beyond the existing corpus.

This plan itself authorizes only documentation, review, and local inspection
until a phase subplan explicitly reaches a runtime gate.

## Launch Rule

After master-program review convergence, launch Phase 0. Phase 0 is a
documentation and inspection phase, not a runtime phase.
