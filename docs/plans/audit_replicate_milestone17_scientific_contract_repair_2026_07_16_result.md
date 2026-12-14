# Audit-Replicate Milestone 17 Result And Re-Audit

Date: 2026-07-16  
Lane: `audit_replicate_controller` only  
Status: `COMPLETE_WITH_COMMIT_PENDING`

## Result

Milestone 17 P1-P6 are complete. Nine of the ten reproduced mission defects
are closed in implementation and local evidence. The tenth, Git
reproducibility, remains `pending_commit_authority`: the generic controller,
tests, HP v2 corpus, plan, usage guide, and result record are not yet all
tracked by the recorded commit. No commit or push was performed.

The controller now derives manifest-run outcomes from runtime status, primary
checks, distinct same-object identity checks and evidence, and vetoes. Runtime
failure, validation failure, timeout, and no-run routes proceed to a ranked
best reconstruction, blocker certificate, reader report, and close. A failed
parent can seed a fresh linked repair without mutating or retaining a runtime
dependency on the parent directory.

Recipe v2 binds the evidence contract to executable checks and a fixed product
artifact contract. All thirteen mission gates must be declared in order;
applicable scientific gates require typed evidence roles, and
`not_applicable` requires certificate evidence. Exact replication cannot reuse
primary checks as same-object checks, and its same-object evidence must state
the object, source location, and identity basis.

The final package contains copied code, an explicit CPU/Python/dependency
environment contract, replay metadata, replay validation, mission-gate
coverage, structural report readback, and report-tree integrity bound into
state and the event chain. The generated readback is explicitly
`automated_structural_readback`; it is not independent scientific review.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit recorded by run | `9e26921acb621f5edda190412b7b90fb360a8169` |
| Command | `PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=-1 python3 -m dynaremcp.cli audit-replicate run --paper docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/paper.json --corpus docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981 --out /tmp/audit_replicate_m17_hp_fresh_v6_20260716 --run-id hp81-m17-fresh-v6` |
| Environment | Python 3.11.15; CPU only; GPU intentionally hidden with `CUDA_VISIBLE_DEVICES=-1`; `PYTHONDONTWRITEBYTECODE=1`; local source loaded with `PYTHONPATH=src` |
| Data version | `deterministic-analytical-fixture-v1` |
| Seeds | N/A: deterministic fixture with no stochastic draws |
| Wall time | 0.360056 seconds in run state |
| Output | `/tmp/audit_replicate_m17_hp_fresh_v6_20260716` |
| Plan | `docs/plans/audit_replicate_milestone17_scientific_contract_repair_2026_07_16.md` |
| Result | this file |

The fresh run completed 9/9 stages, derived `partial_replication`, computed 13
accepted gate rows, passed package replay, and passed `audit-replicate
validate`. The outcome remains partial because the HP corpus has no same-object
historical data or target-output identity evidence.

## Verification

| Check | Result |
| --- | --- |
| Focused contract/restart surface before final re-audit repairs | `46 passed in 9.45s` |
| Focused manifest suite after final re-audit repairs | `24 passed in 7.65s` |
| Full Audit-Replicate lane suite | `567 passed in 112.43s` on the final byte-bound implementation |
| Fresh HP v2 run | closed, `partial_replication`, 9/9 stages |
| Fresh HP validation | accepted, no errors |
| Package replay | accepted; copied-package `hp_result.json` SHA-256 exactly equals the accepted runtime output SHA-256 |
| Gate coverage | 13/13 rows present and accepted for HP |
| Final integrity | entire `report/` file inventory bound to state and one `final_outputs_committed` event |
| Diff whitespace | `git diff --check` clean before close-record update |

## Defect Closure Matrix

| Defect | Status | Closure evidence |
| --- | --- | --- |
| Outcome declared rather than derived | closed | Manifest outcomes are forbidden in recipe v2; reconstruction derives the outcome; relabeled same-object checks are rejected. |
| Failed veto cannot repair or close | closed | Nonzero, timeout, failed-veto, terminal blocker, fresh repair child, immutable parent, and parent-removal validation tests pass. |
| No-run route unwirable | closed | No-run produces a runtime blocker receipt and closes with ranking, reconstruction, blocker, report, and non-executed replay status. |
| Scientific progression prepackaged | closed | Typed foundation sidecars, semantic roles, thirteen gates, distinct same-object identity evidence, and certificate-backed non-applicability are enforced. |
| Evidence contract not enforced | closed | Veto, explanatory, primary, same-object, and required artifact bindings are cross-validated. |
| Git reproducibility missing | pending commit authority | Intended product files remain untracked; no clean-checkout claim is made. |
| Thirteen-gate mission spine missing | closed | Recipe inventory is exact and ordered; generated coverage has computed accepted/blocked/not-applicable states. |
| Final report/provenance tamper accepted | closed | Manifest self-hash plus event binding, complete report-tree integrity, and report/close tamper counterexamples fail validation. |
| Code package not self-contained | closed | Code is copied and hash-bound; replay succeeds after deleting the original synthetic corpus; the environment contract is explicit. |
| Mission counterexamples untested | closed | All named defect classes have focused counterexamples and the full lane suite passes. |

## Final Re-Audit

The second audit reproduced and repaired additional equivalent loopholes found
after the initial implementation:

- final output hashes were initially not event-bound;
- a recomputed manifest self-hash could initially evade provenance detection;
- exact replication initially allowed weak same-object evidence and reused
  primary checks;
- report/package files initially remained in workspace;
- pre-authored readback could initially substitute for generated report
  inspection;
- repair lineage initially needed explicit child-side parent snapshots;
- the package initially omitted its environment contract;
- automated structural readback was not explicitly distinguished from
  independent scientific review;
- `not_applicable` gates initially accepted arbitrary evidence IDs;
- the mission-control validator initially did not validate Milestone 17's
  defect ledger or state summary.

No equivalent implementation gap remains in the scoped local academic recipe
workflow after these repairs. Residual boundaries are:

1. Git/clean-checkout reproducibility is open until a separately authorized
   commit records the intended product files and a clean-checkout proof passes.
2. `EvidenceContract.completion_outcome` remains only for reviewed-existing-
   evidence compatibility plugins. Manifest recipe v2 rejects it. Such replay
   does not establish fresh scientific execution.
3. Historical recipe v1 run directories are preserved as historical evidence
   and intentionally require migration for live execution; they are not
   rewritten in place.
4. Structural readback checks readability and internal label consistency only.
   Material mathematical or scientific decisions still require appropriate
   independent review.
5. The controller executes a source-grounded typed recipe; it does not
   autonomously invent correct mathematics for arbitrary papers or establish
   universal replication capability.

## Decision Table

| Field | Decision |
| --- | --- |
| Decision | `complete_with_commit_pending` |
| Primary criterion | passed for P1-P6; P7 not authorized |
| Veto status | no scoped implementation veto remains; Git reproducibility veto remains open |
| Main uncertainty | clean-checkout behavior of the uncommitted intended product inventory |
| Next justified action | obtain explicit commit authority, commit only the intended Audit-Replicate product set while preserving unrelated work, then run a clean-checkout/package proof |
| Not concluded | universal replication, arbitrary-paper exact replication, independent scientific acceptance, product readiness, publication acceptance, or clean-checkout reproducibility |

## Post-Run Red Team

Strongest alternative explanation: the HP proof may validate one well-formed
deterministic recipe rather than broad scientific generality. That is why the
result closes the typed academic controller contract, not universal scientific
interpretation. A new unseen recipe that passes schema validation but exposes
a new semantic bypass would overturn the claim that no equivalent scoped gap
remains. The weakest evidence is Git reproducibility because the implementation
is still outside the recorded commit; it remains an explicit open defect rather
than a caveat hidden under completion language.
