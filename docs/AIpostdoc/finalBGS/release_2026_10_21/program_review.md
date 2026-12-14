# Master-program review and execution record

Date: 2026-10-21, Asia/Hong_Kong.

Program: `docs/plans/bgs_document_release_master_program_2026_10_21.md`.
Baseline: the 526-page August 12 PDF, SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
Status: **master program independently reviewed and executed through delivery
of the corrected candidate and verified source package; human acceptance and
the explicitly uncompleted exhaustive formal-record requirements remain open**.

Current result: [release_result.md](release_result.md). The original B1–B3 and
C1–C6 plan challenges below remain as history. The delivery adds complete
rendered-v9 coverage, later changed-page/dependency review, current dispositions,
preservation accounting and an independently verified package build.
The actual method and departures from the original stronger rubric are
[recorded explicitly](reviews/final_review_index.md); no universal audit pass
is claimed.

## Independent plan-review dispositions

The two original reports are retained under `reviews/`. Neither is manuscript
acceptance. Their concrete amendments have been integrated into the master
program, without replacing historical review hashes.

| Finding | Disposition and verification |
| --- | --- |
| B1: actual calibration working | Required original expression, derivation, source anchor, dependents, and independent post-repair calculation. R01–R05 plus fresh investment findings are calibration cases. |
| B2: convention mappings | Required exact level/log, detrending, units, and shock conversions at every relevant source/local boundary; corrections reopen dependent chains. |
| B3: independent closure | Every material mathematical repair and consequential dependent transition requires an independent witness. Unchanged conclusion-bearing chains also need challenge. |
| C1: fresh auxiliaries | Fresh isolated `.aux`, `.toc`, and SyncTeX staged beside protected source. The hard-coded +18 offset has been replaced by PDF page-label/destination evidence; 44 focused tests passed. All 28 remaining unlabelled displays were reconciled against their PDF expressions; `manual_display_locations.json` preserves the evidence. |
| C2: restartable substantive coverage | 88 initial ordered segments; exact checks, pending equations/source questions, entry/exit understanding, IDs, and next operation. Root integrates cross-assignment continuity. |
| C3: fresh review context | Detection calibration and later comprehension reviews use fresh context and report passages, without diagnostic answer keys. |
| C4: late-edit invalidation | Preserve actual reviewed hashes; substantive edits reopen affected/dependent and final document judgments. No hash-only rebinding. |
| C5: candidate dependencies | Build from finalBGS; rewrite mutable source inputs into candidate tree; verify unchanged-copy text equivalence and `.fls` inputs before edits. |
| C6: durable evidence | Final source/PDF/logs/manifests/review notes and required renders retained under the release directory; `/tmp` serves as a cache. |

Root's skeptical disposition: the revised plan addresses the known false-pass
mechanism by requiring actual transformations and reader understanding. It can
advance to diagnosis after the baseline mapping checks. Passing this plan does
not predict that the manuscript will pass review.

## Baseline build

Both mission-control validators returned accepted for structural consistency.
An isolated `latexmk -pdf -synctex=1 -interaction=nonstopmode -halt-on-error`
build from `docs/AIpostdoc/finalBGS` completed in 30.6 seconds and produced
526 pages. PyMuPDF extracted text is identical between original and rebuild:
SHA-256 `032414b31077d38fbefd7663586837cad61639030e2b77fe7cf0970098685edb`.
No undefined references/citations or duplicate labels; two overfull and sixteen
underfull boxes are rendering diagnostics to inspect.

The build command/log and comparison are cached under
`/tmp/bgs_release_2026_10_21/baseline_build/`. The protected source/PDF copy is
under `/tmp/bgs_release_2026_10_21/protected_august_snapshot/`. Original repository
files remain unchanged and their baseline identities will be durably preserved.

## Historical Phase 2 frontier (superseded by the delivery result)

The source inventory has 809 heading units and 1,394 display entries. Page labels
now locate the PI examples at physical pages28,120,128. All 1,394 display
entries have page locations, including 28 manual reconciliations where
source-line SyncTeX also referred to the preceding page's spacing box. This
is location evidence; substantive review remains a separate obligation.

Root's saved rendered diagnosis covers PDF1–16,41–115,183–214. Independent
reports cover17–40,116–146,147–182 and331–417. The215–330 central-source
review and418–526 tail review remain active; their reports record actual
completed segments. The mathematical reviewer resumed after a provider usage
limit and is completing the Chapter7 price/wage/investment derivation supplement;
183–214 remains root-authored continuation, not independent evidence.

The next actions are to finish and reconcile diagnosis, bind its actual
substantive records into the inventory, build an unchanged isolated candidate,
then repair in dependency order. No candidate has been copied or edited.
The initialized ledger's pending fields are not substantive reviews, and the
old generic pass fields are not reused. All four scholarly verdicts remain
pending: comprehension, mathematical integrity, source fidelity, and rendering.
