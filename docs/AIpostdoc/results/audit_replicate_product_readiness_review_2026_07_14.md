# Audit-Replicate Product Readiness Review

Date: 2026-07-14

Milestone: `arc_milestone_06_product_readiness_review`

Status: `COMPLETE_WITH_LIMITS_NOT_PRODUCT_READY`

## Verdict

```text
NOT_PRODUCT_READY_SCIENTIFIC_WORKFLOW_PROVEN_BUT_GENERIC_END_TO_END_AUTOMATION_UNVALIDATED
```

Audit-Replicate has two defensible, reviewed scientific reconstruction
packages and substantial local controller machinery. It is not ready for
broader product use. The generic `generic_paper_v1` path initializes,
validates, reports status, and resumes a target-neutral intake directory, but
it deliberately contains no accepted source, scientific, runtime, or report
evidence. Hansen and Born-Pfeifer were completed by expert-authored,
paper-specific scripts and report packages rather than by the generic
controller carrying either paper end to end.

The failed readiness gate is a product-integration result, not a rejection of
the two scientific reconstructions.

## Pre-Run Evidence Contract And Skeptical Audit

| Field | R7 contract |
| --- | --- |
| Question | Is the supported generic Audit-Replicate path reliable, scientifically disciplined, and usable enough to produce a broader-use replication package? |
| Exact baseline | The mission-level one-command contract, the implemented `generic_paper_v1` path, the BGS replay mapping, and the reviewed Hansen and Born-Pfeifer packages. |
| Primary criterion | A generic controller-owned path, rather than paper-specific manual orchestration, carries a target from explicit identity and local corpus through evidence-bound scientific phases to a reproducible report/code package and honest close. |
| Vetoes | Generic execution stops at empty intake; scientific packages are not controller-produced; target-specific core logic is required; restart covers only the scaffold; package portability is untested; or scientific success is substituted for product evidence. |
| Explanatory only | Test count, artifact count, package count, reviewer agreement, numerical match quality, and command success on an empty scaffold. |
| Not concluded | Universal replication, exact author-runtime recovery, scientific truth, publication acceptance, safe unsupervised autonomy, portability, or product readiness. |
| Durable artifact | This result record plus the existing package, run, review, and focused-test evidence cited below. |

The plan passes skeptical audit as an assessment because it uses the product
contract as the comparator and asks who produced the evidence. A looser
baseline such as "two papers were reconstructed" would answer scientific
workflow feasibility but would incorrectly treat expert labor as generic
controller capability. No new model execution was needed to discriminate
these cases.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| mission-level one-command path as comparator | lane mission control | this is the stated product, not an inferred aspiration | readiness judged against internal schemas instead of user-visible behavior | compare mission CLI to the actual parser and fresh generic run | reviewed product baseline |
| existing Hansen and Born-Pfeifer evidence only | R7 runbook | isolates product provenance from another scientific experiment | stale or damaged packages distort the review | run both non-model package verifiers | reviewed evidence set |
| fresh generic-profile smoke | implemented CLI | smallest direct check of current generic behavior | accepted initialization is mistaken for end-to-end success | inspect status, ledgers, runtime validity, and scientific interpretation | engineering diagnostic only |
| BGS replay as process evidence | milestone 04 close | tests mapping of an existing trace | mapped historical artifacts are mistaken for controller-produced science | inspect the replay close nonclaims | replay baseline only |
| focused test suite | repository test contract | checks current controller and R7 evidence boundaries | high test count is promoted to usability or scientific validity | keep test count explanatory | engineering diagnostic only |

## Product Provenance Trace

| Surface | What the controller demonstrably owns | What remains outside the generic path | R7 effect |
| --- | --- | --- | --- |
| BGS profile | initialization, D447 seed inventory, replay mapping, schemas, validators, and local state transitions | fresh BGS scientific reconstruction and final truth | useful regression trace, not a fresh end-to-end product run |
| generic profile | explicit identity, empty typed intake, protected boundaries, validation, status, resume, and one open intake node | corpus ingestion, technical reading, derivation, code alignment, scientific runtime, interpretation, report, and close | primary readiness veto |
| Hansen package | strict package verifier binds corpus, implementations, runs, reader artifacts, and limited verdict | package construction and scientific scripts were expert-authored outside the generic controller | valid scientific package, no generic automation evidence |
| Born-Pfeifer package | strict package verifier binds corpus, Table 2, preflight, Table 4, report, review, and limitations | source resolution, derivation, generated runtime harness, repair, and report synthesis were paper-specific | valid second scientific topology, no generic automation evidence |
| CLI | many bounded subcommands and strong fail-closed validation | no supported mission-form command that accepts paper, corpus, and output and drives the complete workflow | usability and integration fail |

The mission advertises a domain-specific command shaped as
`dynaremcp audit-replicate --paper <paper_id> --corpus <corpus_dir> --output
<output_dir>`. The implemented CLI instead requires a subcommand. Its generic
initializer accepts identity and output, but no corpus argument; the fresh
run records `numerical_runtime_validity: not_run` and
`scientific_interpretation: not_established`.

## Three-Ledger Assessment

### Controller Reliability

Accepted evidence:

- a fresh CPU-hidden generic initialization, validation, status, and resume
  sequence completed without errors;
- the generic run had one open safe intake node, zero accepted scientific
  gates, and no false report or close claim;
- both reviewed package verifiers accepted their bound artifacts without
  model execution; and
- the focused CLI and frontier suite passed `318/318` tests.

Limits:

- reliability is demonstrated for control schemas, evidence binding, and two
  repository-local package verifiers, not for a generic scientific workflow;
- restart was observed only at target-neutral intake, not across corpus,
  derivation, runtime, repair, report, or close transitions;
- clean-checkout and alternate-environment portability remain untested; and
- one Octave/Dynare dispatch failure was repaired within the paper-specific
  Born-Pfeifer harness, not a reusable generic runtime adapter.

Assessment: `ENGINEERING_SUBSTRATE_RELIABLE_WITHIN_TESTED_LOCAL_SURFACES`.

### Scientific Validity

Accepted evidence:

- Hansen closes as
  `BEST_AVAILABLE_RECONSTRUCTION_WITH_SAME_OBJECT_SUPPORT` under a modern
  first-order timing comparison, not exact original-method replication;
- Born-Pfeifer closes as
  `CORRECTED_TABLE4_PRINTED_PRECISION_RECONSTRUCTION_WITH_SAME_SOURCE_OBJECT_SUPPORT`,
  including all 28 Table 2 cells and all 32 corrected same-slope Table 4
  cells; and
- both packages preserve source/code identity, numerical vetoes, alternative
  explanations, falsifiers, and exact nonclaims.

Limits:

- two expert-led cases cannot identify arbitrary-paper reliability;
- same-source-object support is not independent validation;
- neither case recovers exact author runtime or original method;
- no empirical-data, estimation, sampler, private-input, or large-workload
  lane was tested; and
- scientific validity belongs to the reviewed case contracts, not to the
  generic controller.

Assessment: `TWO_DEFENSIBLE_CASE_RESULTS_WITH_NARROW_NONTRANSFERABLE_CLAIMS`.

### Product Usability

Accepted evidence:

- local developers can initialize and inspect a generic run;
- run state and protected boundaries are explicit; and
- each completed paper has a readable PDF, README, verifier, manifest, and
  reproduction commands.

Limits:

- the mission-form one-command surface is absent;
- users must manually bridge controller state, paper-specific scripts,
  scientific judgment, and report assembly;
- generic intake cannot ingest a supplied local corpus or adapter;
- generic status does not advance through the mission workflow spine; and
- there is no demonstrated clean-environment installation and package
  verification path.

Assessment: `EXPERT_RESEARCH_WORKSPACE_USABLE_PRODUCT_WORKFLOW_NOT_USABLE`.

## Decision Table

| Decision | Primary criterion status | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| product readiness | failed: no generic controller-owned paper-to-package path | generic empty-intake and provenance vetoes active | how much of expert scientific work can be represented through a target-neutral adapter contract | build one generic no-model vertical slice over frozen reviewed evidence | product readiness |
| controller reliability | partial: strong local schemas, transitions, and validators | cross-phase and portability evidence absent | behavior across scientific phase boundaries | add controller-owned transitions, restart tests, and negative controls | broad reliability |
| scientific validity | passed narrowly for two case-specific contracts | exactness, independence, and transfer vetoes preserved | third-case and target-neutral transfer | do not run a third paper until generic integration exists | universal capability |
| usability | failed for mission-level workflow | actual CLI/mission mismatch and manual orchestration remain | minimum adapter and report contract needed for a coherent user path | expose one supported generic command and state-derived close | product usability |
| V39 Phase 3B hardening | remain deferred | no malicious-local or deployment integrity trigger observed | future deployment threat model | prioritize generic integration; reopen only on a real trigger | security completion |

## Known-Limitation Ledger

| Priority | Limitation | Evidence | Smallest repair | Promotion condition |
| ---: | --- | --- | --- | --- |
| 1 | generic path stops at empty intake | fresh R7 generic smoke and generic controller contract | controller-owned frozen-evidence vertical slice | one command advances a generic run through typed corpus, evidence, package validation, report, and close transitions |
| 2 | mission CLI does not exist as specified | mission contract versus actual subcommand parser | add a supported generic orchestration command without removing bounded subcommands | CLI integration and negative tests pass without paper-specific core branches |
| 3 | scientific packages were produced outside generic state | package scripts and result provenance | target-neutral adapter/result protocol with controller-owned receipts | Hansen or Born-Pfeifer frozen evidence replays through the generic path without manual run-directory mutation |
| 4 | restart is intake-only for generic profile | R7 status/resume output | interruption tests at adapter dispatch and package/report commit boundaries | no duplicate or skipped transition under injected interruption |
| 5 | package portability untested | both pilot close records | clean-checkout verification with declared environment, no scientific rerun | both packages verify from tracked inputs in a clean checkout |
| 6 | expected tool metadata can be overstated | Born-Pfeifer R5 review | reusable expected-versus-observed environment schema | next generic package preserves the distinction without hand repair |
| 7 | source and runtime adapters remain paper-specific | Hansen and Born-Pfeifer implementation paths | typed adapter boundary with target-neutral core and explicit scientific plugin ownership | a second adapter uses the same core contract without core branching |
| 8 | case coverage is narrow | two-case close | only after integration, choose a third tractable topology | third case tests already-abstracted controller behavior under a predeclared scientific contract |

## Next Frontier

```text
GENERIC_REVIEWED_EVIDENCE_END_TO_END_VERTICAL_SLICE
```

The next action is engineering, not another broad scientific run. Build a
generic controller-owned vertical slice over one frozen reviewed package. It
must accept explicit identity plus a local immutable corpus/package input,
record typed adapter receipts, advance controller state through evidence and
package-validation gates, survive injected interruption without duplicate
effects, and emit a state-derived limited close. Paper-specific scientific
logic may live behind an adapter, but paper IDs and target-specific branches
must not enter the core controller.

Passing that slice would establish integration feasibility only. It would not
establish fresh-paper automation, scientific correctness, universal
replication, portability, or product readiness.

## Run Manifest

| Field | Value |
| --- | --- |
| git commit | `850ded4d82ebfd95b8a0bf18b184dd88c703f1dc` |
| worktree | dirty shared worktree; no commit or cleanup performed |
| environment | Python 3.11.15; Linux 6.6.87.2-microsoft-standard-WSL2 x86_64 |
| CPU/GPU | CPU-only assessment; `CUDA_VISIBLE_DEVICES=-1` set for the fresh generic smoke; no GPU initialization |
| data version | reviewed repository-local Hansen and Born-Pfeifer package manifests; no new data |
| random seeds | N/A; no stochastic or model execution |
| model execution | none during R7 |
| focused suite | `318 passed in 43.44s` |
| generic smoke output | `/tmp/audit_replicate_r7_generic_smoke_20260714` |
| plan | `docs/plans/audit_replicate_academic_science_pivot_visible_execution_runbook_2026_07_14.md` |
| result | `docs/AIpostdoc/results/audit_replicate_product_readiness_review_2026_07_14.md` |

Commands actually run:

```bash
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 -m pytest tests/test_audit_replicate_cli.py tests/test_audit_replicate_born_pfeifer_control.py tests/test_audit_replicate_scientific_frontier.py -q
PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/10_report_and_code_package/verify_hansen_pilot_package.py --check
PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/10_report_and_code_package/verify_born_pfeifer_table4_package.py --check
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --profile generic_paper_v1 --paper-id r7-readiness-smoke --title "R7 readiness smoke" --out /tmp/audit_replicate_r7_generic_smoke_20260714
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate status /tmp/audit_replicate_r7_generic_smoke_20260714
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate resume /tmp/audit_replicate_r7_generic_smoke_20260714
```

## Post-Run Red Team

- Strongest alternative explanation: the generic controller may be closer to
  completion than this verdict suggests because many reusable schemas and
  subcommands already exist. That does not overturn the primary veto: none
  produced either reviewed scientific package through a generic run.
- Result that would overturn the verdict: one supported, target-neutral,
  controller-owned command reproduces a reviewed package from frozen local
  inputs with state-derived receipts, restart evidence, report, and close,
  followed by a fresh scientifically valid case using the same core.
- Weakest part of the evidence: no clean-checkout test was authorized or
  attempted, so portability is unknown rather than known to fail.
- Nonclaim boundary: this review neither invalidates the two scientific
  results nor authorizes product/default promotion, publication, new model
  execution, install, network, GPU, commit/push, or destructive action.
