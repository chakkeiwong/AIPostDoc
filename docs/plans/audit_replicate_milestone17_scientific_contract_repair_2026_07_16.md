# Audit-Replicate Milestone 17 Scientific Contract Repair Plan

Date: 2026-07-16  
Lane: `audit_replicate_controller` only  
Status: `COMPLETE_WITH_COMMIT_PENDING`  
Defect ledger: `docs/AIpostdoc/audit_replicate_controller/mission_defect_backlog_2026_07_16.json`

## Objective

Repair the generic Audit-Replicate controller so its scientific outcome is derived from validated evidence, failure and no-run paths close honestly, mission gates and evidence contracts are enforced, final packages are integrity-bound and replayable, and the repository is left ready for a separately authorized reproducibility commit.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the generic paper/corpus controller produce an evidence-derived scientific verdict and a durable reconstruction or blocker package across success, failure, repair, and no-run routes? |
| Baseline | The live 2026-07-16 generic recipe executor plus the ten reproduced audit defects. |
| Primary criterion | All implementable Milestone 17 defects close with focused counterexample tests; the full Audit-Replicate suite passes; a fresh success run, terminal-blocker run, no-run run, repair attempt, tamper check, and package replay all behave according to contract. |
| Vetoes | User-declared outcome remains authoritative; failed veto cannot reach a blocker package; no-run cannot close; exact replication lacks same-object evidence; evidence-contract fields remain unbound; a required mission gate can be omitted; manifest/report tamper validates; package replay depends on the original corpus; existing reviewed-case compatibility regresses. |
| Explanatory only | Test count, line count, stage count, artifact count, wall time, and file count. |
| Not concluded | Universal paper interpretation, arbitrary-paper exact replication, paper correctness, product readiness, publication acceptance, or clean-checkout reproducibility before a commit exists. |
| Durable artifacts | Defect ledger, this plan, implementation and tests, result record, final re-audit, updated mission control, and commit-readiness inventory. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Preserve nine execution stages | Existing core and restart evidence | Stage count is not the defect; missing semantic gate coverage is | A stage rename hides missing science | Add explicit thirteen-gate coverage mapping | reviewed baseline |
| Outcome rules live in the recipe but verdict authority lives in the controller | Paper-specific evidence differs across papers | Keeps the engine target-neutral without accepting a predeclared answer | Rules merely encode the desired label | Require ordered rule evaluation, exact-route prerequisites, and negative counterexamples | implementation hypothesis |
| Terminal failures continue to report/close | Mission requires best reconstruction plus blocker evidence | A scientific failure is still a reportable result | Failure is mislabeled successful | Distinguish blocker close from primary-criterion pass | reviewed requirement |
| Repairs create linked fresh attempts | Input snapshots and event logs are immutable evidence | Avoids mutating an already evaluated run | Repair loses lineage or duplicates runtime | Parent-run hash and repair reason must be recorded; fresh output required | reviewed design |
| No-run uses blocker evidence and existing candidate artifacts | No executable route may still support reconstruction | Allows strongest defensible non-runtime close | No-run is promoted to partial/exact replication | Outcome policy forbids exact/partial when runtime was not executed | reviewed requirement |
| Final reports are deterministic and hash-bound | Current report files are post-close side effects | Tamper detection requires a final integrity surface | Circular report hash or non-idempotent rewrite | Add a finalization manifest over report files and validate it | implementation hypothesis |
| Package copies declared code and replay metadata | Current hash-only manifest is not self-contained | Supports local reproduction from the package root | Package silently imports original corpus | Replay test hides the original code path | reviewed requirement |
| Git closure is a separate final gate | Commit/push is a Tier C boundary | Prevents false clean-checkout claims | Implementation is called complete while untracked | Git inventory and explicit pending status | hard boundary |

## Dependency Order

```text
P0 control-plane reopen and contract freeze
-> P1 evidence-contract binding and outcome derivation
-> P2 terminal failure/no-run closure
-> P3 linked repair attempts
-> P4 thirteen-gate coverage and package/report integrity
-> P5 pilot migration and regression expansion
-> P6 full verification and mission re-audit
-> P7 commit-authorized clean-checkout proof (not authorized in this scope)
```

P1 precedes all terminal-path work because blocker and no-run behavior cannot be classified honestly while the recipe still owns the verdict. P2 precedes P3 because repair lineage needs a well-defined terminal alternative. P4 follows the outcome and failure semantics so final reports and packages bind the correct scientific state. P5 migrates real fixtures only after the schema and semantics stabilize. P6 cannot close a defect based on focused tests alone.

## Phase Contracts

### P0: Control Plane And Baseline

Objective: record Milestone 17 and preserve the reproduced baseline. Entry: ten audit findings and the 557-test baseline. Artifacts: defect ledger, this plan, active frontier. Checks: lane validator. Evidence: exact counterexamples and dependency map. Forbidden: rewriting Milestone 15 history as if it never occurred. Handoff: validator accepts Milestone 17. Stop: control-plane inconsistency cannot be repaired locally.

### P1: Outcome And Evidence Contract

Objective: make verdict authority and contract coverage executable. Entry: P0 accepted. Artifacts: typed outcome rules and cross-reference validation. Checks: incompatible-outcome, same-object, veto/diagnostic/artifact binding tests. Evidence: derived outcome receipt. Forbidden: final outcome copied from an input label. Handoff: identical evidence has one derived result. Stop: a target-neutral rule contract proves impossible without changing mission scope.

### P2: Failure And No-Run Closure

Objective: make scientific failure reportable. Entry: P1 outcome semantics. Artifacts: runtime failure receipt, validation blocker certificate, no-run document, terminal reconstruction/report. Checks: nonzero, timeout, failed-veto, and no-run closes. Evidence: closed blocker packages. Forbidden: runtime failure called indeterminate when exit status is known; no-run called exact/partial. Handoff: all terminal routes close honestly. Stop: only an unknowable in-flight non-idempotent effect may remain indeterminate.

### P3: Repair Attempts

Objective: operationalize repair without mutating evidence. Entry: P2 terminal semantics. Artifacts: `repair` CLI/service and parent linkage. Checks: failed parent plus successful child, no duplicate runtime, immutable parent. Evidence: parent and child manifests/hashes. Forbidden: editing the snapshotted parent corpus or replaying a received failed result as repair. Handoff: repair lineage validates. Stop: repair would require prohibited external action.

### P4: Gate Coverage, Integrity, And Package Replay

Objective: enforce mission gates and final deliverable integrity. Entry: P1-P3 stable. Artifacts: thirteen-gate coverage receipt, copied code package, replay manifest, final integrity manifest. Checks: missing gate, manifest/report/close tamper, original-corpus-independent replay. Evidence: validation and replay receipts. Forbidden: arbitrary role names satisfying semantic gates; hash-only package called self-contained. Handoff: deliverables validate independently. Stop: package replay needs an undeclared external dependency.

### P5: Fixture Migration And Tests

Objective: migrate real and synthetic fixtures. Entry: P4 schemas stable. Artifacts: synthetic success/blocker/no-run/repair fixtures and HP recipe migration. Checks: focused tests and fresh HP run. Evidence: new run reports. Forbidden: HP-specific core branches. Handoff: all focused tests green. Stop: HP scientific question changes materially.

### P6: Full Verification And Re-Audit

Objective: determine honest closure. Entry: P5 green. Artifacts: consolidated result and final audit. Checks: mission validator and full `tests/test_audit*.py`. Evidence: command/run manifest, decision table, residual gaps. Forbidden: test count used as scientific proof; Git gap closed without commit. Handoff: Milestone 17 `complete_with_commit_pending` or honest partial status. Stop: remaining defect crosses a true authority boundary.

### P7: Clean-Checkout Proof

Objective: close Git reproducibility. Entry: explicit commit authority and P1-P6 complete. Artifacts: tracked inventory, commit, clean-checkout/package replay. Checks: supported workflow from committed contents. Forbidden: dirty-tree wheel substituted for clean checkout. Handoff: full completion. Stop: no commit authority.

## Repair Loop

```text
classify against the unchanged evidence contract
-> run the smallest discriminating test
-> patch the owning module or fixture
-> rerun the focused counterexample
-> rerun affected compatibility tests
-> continue only after the current invariant holds
```

## Skeptical Plan Review

Verdict: `PASS_WITH_COMMIT_BOUNDARY`.

The sequence is correct because outcome authority is repaired before failure classification; terminal failure semantics exist before repair lineage; integrity binds stable reports rather than an evolving schema; and pilot migration occurs after contracts stabilize. Rejected alternatives include patching reports before verdict authority, retrying blocked stages in place, treating no-run as runtime success, using test counts as closure, and claiming clean-checkout reproducibility without a commit.

The main compatibility risk is reviewed-evidence plugins, whose historical verdicts are reviewed facts rather than manifest-derived fresh outcomes. They remain a separate compatibility path with explicit `reviewed_existing_evidence` limits.

Milestone 17 may become `complete_with_commit_pending` after P1-P6 only if every implementable defect is closed and the final re-audit finds no equivalent gap. Full completion requires P7.

## Execution Close

P0-P6 completed on 2026-07-16. The focused counterexamples, fresh HP v2
proof, package replay, parent-independent repair lineage, final integrity
checks, mission validator, and full lane suite passed. The final re-audit and
decision record are in
`docs/plans/audit_replicate_milestone17_scientific_contract_repair_2026_07_16_result.md`.

P7 remains pending because the intended product inventory is not yet fully
tracked and this scope did not authorize commit/push. No clean-checkout
reproducibility claim is made.
