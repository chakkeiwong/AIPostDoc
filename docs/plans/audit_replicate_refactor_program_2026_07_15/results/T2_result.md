# T2 Green Baseline Result

Date: 2026-07-15  
Status: `PASS_WITH_RECORDED_T3_INPUT_GAP`  
Git baseline: `9e26921acb621f5edda190412b7b90fb360a8169`

## Skeptical Preflight

The baseline was split into lane correctness, numerical checks, clean-checkout
reproducibility, and unrelated repository diagnostics. This prevents an
ignored scientific input, a sandbox socket restriction, or another lane's live
state from being mislabeled as an Audit-Replicate numerical defect.

`CUDA_VISIBLE_DEVICES=-1` was set before Python import for every scientific
test. No model process, GPU process, network request, or source mutation was
performed.

## Results

| Ledger | Result | Interpretation |
| --- | --- | --- |
| Audit-Replicate lane | `637 passed in 92.61s` | lane baseline is green |
| Generic tar-archive candidate | `4 passed in 0.13s` | new core has no ignored input dependency |
| Aguiar tar-archive test | `1 failed, 9 errors, 4 passed` | accepted raw MAT files are absent from tracked archive |
| Default repository diagnostic | `8 failed, 1776 passed, 1 skipped` | all failures are outside this lane |

The repository-wide failures were classified as follows:

- one AI Junior PI mission-state expectation changed by the protected active
  industry-macro lane;
- four real-socket tests were denied by the execution sandbox;
- two historical AI Junior PI Phase 5B validation failures;
- one AI Junior PI product-runtime dirty-worktree expectation affected by the
  active other-lane changes.

None authorizes an edit outside Audit-Replicate.

## Clean-Checkout Contract Repair

The first broad tar-archive probe produced 76 legacy failures because those
tests deliberately call `git cat-file` for a historical golden blob. A tar
archive has no `.git` object database. The test plan was corrected visibly:
tar archives prove the new generic package and durable scientific payloads;
legacy Git-object fixtures require a clean Git checkout. The working-tree
legacy suite already passed as part of the 637-test lane run.

## T3 Input Gap

The accepted Aguiar decision-rule extraction binds to ten ignored MAT files,
each about 18.5 MB. A clean tracked archive therefore cannot repeat raw MAT
extraction or cross-seed identity checks. T3 must promote a compact,
case-local, read-only witness under `src/dynaremcp/audit/cases/`; it must not
modify the protected `docs/AIpostdoc` tree.

The witness may establish replay reproducibility for extracted matrices,
metadata, source hashes, numerical veto summaries, and point moments. It
cannot establish raw MAT availability in a clean checkout or fresh model
execution.

## Decision

T2 satisfies its evidence contract. T3 begins with a precise missing-input
condition rather than a numerical or implementation blocker.
