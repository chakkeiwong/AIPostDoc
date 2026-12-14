# Audit-Replicate Milestone 19 Result

Date: 2026-07-17  
Plan: `docs/plans/audit_replicate_milestone19_reviewed_recipe_l3_closure_2026_07_17.md`  
Result: `bounded_L3_same_provider_review_complete_three_controller_gaps_closed`  
Commit status: `committed_clean_checkout_verified`

## Decision

Milestone 19 completes the target-neutral engineering path from an L2
`draft_unreviewed` bundle through typed scientific review, static recipe-v2
compilation, the existing nine-stage manifest workflow, restart, linked repair,
report, and close.

P5 now closes the three remaining controller gaps at a bounded L3 level. Two
new source-specific papers traversed fresh L2 production, typed review, static
recipe compilation, paused execution, restart, all nine controller stages,
report/package generation, and close without manual state mutation or a
paper-specific generic-core branch. Baxter-King exercised the command path;
Grossman-Saffer exercised the true-blocker/no-run path. Therefore:

```text
arc_gap_02_generic_scientific_stage_production = closed
arc_gap_04_replace_manual_scientific_orchestration = closed
arc_gap_05_real_scientific_adapter_implementations = closed
L3 = bounded_complete_with_same_provider_review_limit
```

## Phase Results

| Phase | Result | Evidence |
| --- | --- | --- |
| P0 | Complete | Milestone 19 is validator-bound; Milestone 18 historical completion is still checked even when no longer active. |
| P1 | Complete | `audit_scientific_review.v1` binds distinct producer/reviewer identities, an independence declaration, all eight L2 artifacts, source checks, findings, limitations, repairs, nonclaims, and a complete recipe-v2 decision. Actual reviewer independence remains external evidence. |
| P2 | Complete | Static compiler retains the complete L2 bundle and review, checks unchanged corpus inventory, validates recipe v2, and emits `reviewed_recipe_candidate_L3_unproven` without execution. |
| P3 | Complete | Reviewed candidates enter the existing `ManifestRecipePlugin` and `AuditWorkflow`; command mode requires explicit operator opt-in, while no-run mode traverses without runtime success. Restart and linked repair preserve provenance and the parent. |
| P4 | Complete | Two fresh deterministic v2 engineering pilots traversed all nine stages; focused restart/repair/tamper counterexamples pass. |
| P5 | Complete with review limit | Baxter-King closed as `partial_replication`; Grossman-Saffer closed as `true_blocked_with_reconstruction`; both typed reviews are fresh-context same-provider evidence because provider-external Claude review was unavailable. |
| P6 | Complete with limits | Both run validations, both result readbacks, 587 lane tests, both mission validators, generic-core scan, control-plane close, and the repaired clean-checkout proof pass; provider-external review remains unclaimed. |

## Engineering Pilot Evidence

Both final pilots were fresh, local, deterministic, CPU-hidden engineering
fixtures under `/tmp`. They are not scientific or held-out evidence.

| Pilot | Runtime | Outcome | Candidate manifest SHA-256 | Run manifest SHA-256 |
| --- | --- | --- | --- | --- |
| `m19-engineering-command-v4` | Explicitly opted-in local Python command | `exact_replication` for the declared synthetic integer fixture | `191fc773410244980dbab4f42d9964623c30eaccbfaf1dff814a8b6a171b09a4` | `743204c36a12ef38741efd32ef69fbe08e073143bc719c82104396adfded8f68` |
| `m19-engineering-no-run-v4` | No execution | `no_defensible_reconstruction`, `evidence_insufficient` | `2bbc95ebe163250cd7d71b6d7e89ca2cfe4c5d062672b2ef851b4a041c9b0f1e` | `5df5e0d5e562269b8980c452e86e6d8d2cc68bd2b286a916b09c465d5a8c65f7` |

The final v4 report hashes are
`3580f46a0742752964d44c5688caaba13c62819a3cc7a848841cee7022fca66f`
and `8cf409bb7142d3733a0a4598968ae7e4b924d8c78e5c8beb7711b9d4013212b4`.
Both runs validate with nine completed stages. The command pilot’s manifest
records the explicit runtime opt-in; the no-run receipt records zero process
execution and a failed runtime criterion rather than success.

An earlier v1 pilot attempt passed functionally but exposed that L2/review/
compiler payloads were not first-class evidence artifacts. That was an
engineering provenance defect. The same contract was repaired by retaining and
hash-validating all eight L2 artifacts and promoting the review/candidate/static
receipts at intake. Fresh v2 directories confirmed that repair. Paper-byte
binding, minimal eight-artifact snapshots, compile-time exact non-eligibility,
and precise review-role labeling required later fresh attempts; the final v4
rerun supplies the durable evidence.

## Source-Specific P5 Evidence

| Pilot | Runtime | Outcome | Recipe SHA-256 | Run report SHA-256 |
| --- | --- | --- | --- | --- |
| Baxter-King | One CPU-only command plus mandatory package replay | `partial_replication`; `source-constrained-filter` selected | `eeeee37e024eff1e5ea90d3992e055a0fcfd36d631fc20daa53199da4e379dea` | `59ad0b401747331ac08deb0a275c645d17d5a9a553d8a2fb1a8bba18157989fb` |
| Grossman-Saffer | `no_run`; durable `process_count: 0` | `true_blocked_with_reconstruction`; `source-wls-logit` selected | `4c62b012145215f96903d465a5738c0c91f605c8f3d1f976a51fc1e2ad82c70f` | `0dbf2bd6880dd2eb9e66ee32828a1be9a7439383b81f55c5afe458cb64bd73c1` |

Both fresh final runs validate with all nine stages. Baxter-King passed every
frozen hard veto at `1e-12`; the full constrained-weight error was
`2.42861286636753e-17`, while the unconstrained baseline's commensurate error
was `0.0068315158200134285`. Grossman-Saffer preserved a true scientific
blocker and exact overturning evidence without running a process or claiming a
coefficient, table, policy simulation, exact, or partial replication.

The first Grossman-Saffer run revealed that zero-process evidence existed only
in stage diagnostics, not in the durable runtime receipt. The repair added
`process_count: 0` to the no-run receipt and focused assertions. Result
pre-readback then found the reader report used a shorter recipe overturning
summary instead of the full accepted certificate. The generic renderer was
repaired to include the exact blocker, zero process count, and all certificate
overturning evidence. The same frozen candidate was rerun in fresh `v3`; no
scientific contract changed.

## Verification

Control-plane baseline and P0 repair:

```text
mission validator: accepted, zero errors
mission-control focused suite: 56 passed
```

Focused P1-P4 suite:

```text
7 passed in 2.69s
```

Focused and compatibility surface:

```text
91 passed in 10.46s
```

Complete Audit-Replicate lane:

```text
587 passed in 108.58s
```

Commit and clean-checkout proof:

```text
implementation/evidence commit: fa9ff36152060372cd4ebfbc68fe583166838417
first detached result: 2 failed, 585 passed
failure: four retained Matlab witnesses were still stored as normalized LF blobs
repair commit: cf3daa280e114cc233945bfebb41330084a0eb3c
repaired detached result: 587 passed in 110.90s
lane mission validator: accepted, zero errors
repository mission validator: accepted, zero errors
```

The first detached failure was a valid provenance veto rather than a scientific
or controller failure. The worktree, package manifest, and historical-operator
diagnostic all expected the archived CRLF payloads, but the first commit still
contained the older normalized LF blobs. The repair re-indexed only
`calculate_moments.m`, `environment.m`, `key_moments.m`, and `solve_uhlig.m`
under the committed `-text` attribute. Their detached SHA-256 values then
matched the package manifest exactly before the full suite passed.

## Review Independence Boundary

Both source reviews use distinct fresh-context Codex reviewers and are
independent from the deterministic L2 producer in the controller's typed
identity sense. The configured Claude gate was denied by external-disclosure
policy before review. This evidence is therefore same-provider, not
provider-external. That limits reviewer-portability claims but does not reopen
the literal controller gaps, whose closure contracts require fresh scientific
production, controller-owned transitions, reusable typed adapters, provenance,
vetoes, and nonclaims rather than a particular review provider.

## Decision Table

| Field | Status |
| --- | --- |
| Decision | `bounded_L3_same_provider_review_complete_three_controller_gaps_closed` |
| Primary engineering criterion | Passed |
| Primary scientific/L3 criterion | Passed for the bounded two-paper contract; provider-external review remains unproven |
| Hard veto status | No authority/provenance bypass reproduced in focused or full tests |
| Main uncertainty | Efficiency and correctness beyond two reviewed papers, plus cross-provider reviewer portability |
| Next justified action | No automatic successor; use the workflow for bounded academic work or define new scope for broader claims |
| Not concluded | Universal replication, autonomous invention of paper mathematics, provider-external review portability, product readiness, or publication acceptance |

## Run Manifest

| Field | Value |
| --- | --- |
| Git baseline | `94022b9bb46cd4a3912974bd268ef2dc14b898ef`; implementation/evidence commit `fa9ff36152060372cd4ebfbc68fe583166838417`; clean-checkout repair commit `cf3daa280e114cc233945bfebb41330084a0eb3c` |
| Commands | Focused pytest, full `tests/test_audit*.py`, two `compile-reviewed`, two `run-reviewed`, both mission validators, and detached clean-checkout verification |
| Environment | Active Python 3.11; `PYTHONPATH=src`; `PYTHONDONTWRITEBYTECODE=1` |
| CPU/GPU | Deliberate CPU-only execution; `CUDA_VISIBLE_DEVICES=-1`; no GPU use |
| Data | Baxter-King source/formula and maintained-comparator corpus; Grossman-Saffer paper/design corpus without the historical panel |
| Seeds | N/A: deterministic operator; no execution for the blocker path |
| Wall time | Baxter-King 28.25s including pause-to-close interval and replay; final Grossman-Saffer no-run 0.52s |
| Outputs | `/tmp/audit_m19_p5_baxter_king_run_v1`, `/tmp/audit_m19_p5_grossman_saffer_run_v3`, repository implementation/tests/docs |
| Plan | `docs/plans/audit_replicate_milestone19_reviewed_recipe_l3_closure_2026_07_17.md` |
| Result | This file |

## Post-Run Red Team

Strongest alternative explanation: the typed-review path may still mainly show
that expert fresh-context reviewers can encode complete recipe-v2 objects from
well-bounded papers. Two pilots do not measure the cost, correctness, or
reliability of doing so across broad paper classes.

What would overturn the engineering result: a draft/review/candidate tamper
that validates, a command candidate that runs without opt-in, a no-run path
that reports runtime success, a repair that changes its parent, a reviewed run
that loses the eight L2 payloads, or a paper-specific branch in generic code.

Weakest evidence: cross-provider review independence and breadth beyond two
papers. Baxter-King's deterministic numerical comparison supports constraint
compliance only, not statistical or substantive filter superiority.

## Commit Boundary

The implementation and evidence were committed in `fa9ff36152060372cd4ebfbc68fe583166838417`.
The detached check exposed the four-file line-ending defect; the exact
provenance repair was committed in `cf3daa280e114cc233945bfebb41330084a0eb3c`.
That repaired commit passed all 587 lane tests and both mission validators from
a detached clean worktree. Unrelated AI Postdoc/industry changes remained
outside both commits. This establishes committed-tree reproducibility for the
tested Audit-Replicate surface, not universal replication or product readiness.
