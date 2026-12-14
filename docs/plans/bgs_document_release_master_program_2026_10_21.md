# BGS document release master program

Date: 2026-10-21 (Asia/Hong_Kong).
Owner: Codex executing the PI's instruction to create, thoroughly review, and
execute this program. Status: **v166 designated the final release by the user
on 2026-10-25, with release, Git commit and push explicitly authorized.
Preservation and changed-page checks pass. Continuous whole-book reading,
independent reader assessment, equation/source verification, earlier deletion
reconciliation and a matching standalone source-package rebuild remain
documented follow-up work. Release approval does not mark those checks complete**.

Current final PDF: [bgs_final_2026_10_25.pdf](../AIpostdoc/finalBGS/bgs_final_2026_10_25.pdf),
636 pages, SHA256
`f87371ee7588f64d0ae30270b89e4b035af3f10031b1d0c742dd1e3ab732bf1c`.
It preserves the exact v166 PDF committed at
`b0a7415923ed5a3f87051e176cc9f1e2c64ab95b`.
The [language and exposition plan](bgs_whole_document_language_repair_2026_10_24.md)
and its [result and remaining-work assessment](../AIpostdoc/finalBGS/release_2026_10_21/revisions/language_2026_10_24/result.md)
record the latest repairs and their limits. The
[October 25 release record](../AIpostdoc/finalBGS/bgs_final_release_record_2026_10_25.md)
records the user's release decision separately from review coverage.

## October 25 release execution and skeptical preflight

The current task is to make the approved PDF the final edition in `finalBGS`,
update the records, commit the release files and push `main` to `origin`.
The user explicitly requested all four actions. The old edition is dated
August 12; no `bgs_final_2026_06_12.pdf` exists. Retain the August PDF at its
existing path because historical comparisons refer to its exact bytes, and
replace the current-release pointers with the October 25 edition.

Preflight passes for this packaging task: the exact comparator is committed
v166, not the older v15 source package; the new PDF must have the v166 hash and
636 pages. Copying the verified bytes preserves its equations, navigation and
rendering. Its title-page revision date remains October 24; October 25 is the
release date. This is a release designation, with no new manuscript-body or
scientific progress claim. A successful copy cannot establish comprehension,
mathematical correctness or completion of unfinished review.

Execute in dependency order: verify the committed PDF and frozen-input hashes;
copy the PDF; update the release record, manifest and current pointers; check
the PDF hash, page count, navigation, record links and staged diff; commit only
these release changes; push without force; confirm the remote commit. Preserve
the two unrelated scholarly-audit harness edits. A hash mismatch, broken link,
unexpected staged file or remote divergence requires investigation before the
affected step. No rebuild or economic-model execution is needed because the
approved PDF bytes are unchanged.

## Earlier packaged candidate

Protected packaged candidate: `release_2026_10_21/bgs_monograph_candidate_2026_10_23_v15.pdf`
under `docs/AIpostdoc/finalBGS`, 531 pages, SHA256
`429c9fd09e83639dad51c05df90cd80304c1c369cf1463ab4511eb2e868a889f`.
The [refreshed execution plan](bgs_monograph_recurrence_execution_plan_2026_10_22.md)
records the restoration work and remaining dependencies; the
[result](../AIpostdoc/finalBGS/release_2026_10_21/revisions/recurrence_2026_10_22/execution_result_2026_10_23.md)
binds the delivered source archive, review coverage and clean rebuild. Earlier
records below retain their dated scope; the October 25 instruction supersedes
their pending-release status only for the approved v166 PDF.

## Original output contract (historical planning baseline)

The program originally aimed to produce a revised, reproducibly buildable
version of the complete 526-page
`docs/AIpostdoc/finalBGS/bgs_final_2026_08_12.pdf`. The prepared economist or
quantitatively trained committee reader must be able to follow the economic
argument, reconstruct nontrivial mathematical transitions, and distinguish
source results, explicit local deductions, unresolved source questions, and
empirical evidence without keeping the source papers or repository open.

That planning contract produced the v166 source tree and PDF under
`docs/AIpostdoc/finalBGS/release_2026_10_21/`, together with the consolidated
review records and build manifest. The August snapshot remains intact as the
historical comparator. The October 25 release copy is the current output under
`docs/AIpostdoc/finalBGS/bgs_final_2026_10_25.pdf`; temporary build outputs,
baseline copies and rendering caches remain under `/tmp/bgs_release_2026_10_21/`.

At the program's inception, the user authorized execution of this document work, including ordinary
local source editing, builds, source inspection, and review. Finish the complete
candidate and all agent-verifiable checks before presenting the final human
readability/release decision. Do not request redundant permission to start a
phase. Human acceptance cannot be inferred from this execution instruction.
External publication, commits/pushes, new scientific experiments, model/data
changes, installs, and changed scientific scope were outside that initial
authorization. The explicit October 25 instruction above subsequently
authorizes final PDF release, commit and push.

The existing diagnosis is
`docs/plans/bgs_release_mathematical_and_reader_audit_2026_10_21.md`.
Its five findings are known calibration cases, not the full work queue.

## Question, evidence, and skeptical audit

The question is whether the complete report states correct mathematical
relations under explicit assumptions and supplies the reasoning needed to
understand them. The exact comparator is the August PDF, SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`, its
compiled active source, and technically inspected canonical/source equations.

Primary acceptance requires substantive coverage of the entire rendered
document, all confirmed mathematical and essential explanatory defects repaired
in the TeX, independent verification of the repairs and downstream chains, and
a complete final read. Final human comprehension and release acceptance remain
the PI's decision. A local deliverable may be ready for that decision without
pretending that it has already received it.

Release vetoes: wrong relations or targets; essential undefined symbols;
level/log, real/nominal, timing, conditioning, or units mismatches; omitted
nontrivial steps; source drift; unsupported factual/numerical assertions;
missing substantive coverage; generic review evidence; stale review bindings;
content lost to make the report shorter; and unreadable or broken rendering.
An accurately explained uncertainty can remain if the conclusion does not
assume its resolution. It cannot excuse a false established claim.

Counts, successful compilation, search hits, favorable reviewer language, and
validator acceptance are explanatory diagnostics only. They cannot promote a
candidate. No new claims about exact full-BGS replication, posterior
convergence, empirical truth, or general autonomous-review capability follow.

The preflight identifies the main ways the program could succeed on paper but
fail for the reader: editing an inactive duplicate; inheriting the old generic
pass labels; reviewing equations individually without the implications between
them; fixing notation locally while breaking later uses; replacing missing
science with caveats; and collecting reviews instead of changing the PDF.
The checks below target those failures directly.

| Material assumption | Provenance and justification | Early discriminating check | Status |
| --- | --- | --- | --- |
| The named PDF is the baseline | Explicit PI request | Hash and clean isolated rebuild, text comparison, compiled include paths | Baseline |
| Graduate mathematical preparation, no repository knowledge | Existing reader contract and reported gaps | Reader explains the local transition using preceding text alone | Working reader assumption |
| Existing source corpus can support repairs | Existing BGS/SW/GK/OBC foundation | Open exact cited technical sections; retrieve bounded public sources if needed | Source availability hypothesis |
| Old inventories are useful navigation | Existing 1,394 equation entries and 809 units | Regenerate with current build; reconcile actual pages and conditionals | Untrusted navigation aid |
| Independent model review adds evidence | Applicable scholarly and colleague-review instructions | Reviewers expose actual failures and supply algebra/reader questions | Hypothesis, not human certification |
| Whole content can be retained | Release request concerns defects, not scope reduction | Investigate every removed equation, claim, citation, qualification, and derivation | Preservation requirement |

## Decision branches

The output contract above controls the choice. Branch A, patching only the PI's
examples, has high immediate feasibility but fails whole-volume coverage.
Branch B, another generic automated ledger pass, has low cost but has already
accepted the known defects. Branch C, a broad rewrite, risks losing sources,
mathematics, and existing valid arguments. Branch D, a staged whole-document
diagnosis followed by focused repairs and independent regression, offers the
strongest direct satisfaction of the contract with bounded local changes.
Select D; use A only as its calibration, B only for coverage/build diagnostics,
and C only if a particular section demonstrably needs reconstruction.

## Phase 0 — Review this program before execution

Root performs the skeptical/default audit above. Two independent read-only
Codex colleagues challenge (a) mathematical/source verification and (b)
coverage, reader testing, execution practicality, and false completion. This
delegation follows the repository's Web + Claude/colleague problem-solving
rule and independent scholarly review requirement. Use native
`collaboration.spawn_agent`, inherited configured model, no shell/provider
worker or new billing. Review packets specify this plan, the diagnostic note,
the exact PDF/source, and existing audit tools. Initial maximum: two reviewers
and one focused follow-up each. A reviewer must report concrete blocking gaps,
not merely agreement. Root patches the plan and records dispositions in
`program_review.md`. Unresolved material execution defects block the affected
phase; independent safe preparation continues.

## Phase 1 — Bind and calibrate

Run the required mission validators (structural evidence only). Copy a protected
baseline outside the source tree. Rebuild the exact August wrapper from
`docs/AIpostdoc/finalBGS` using `latexmk -pdf -synctex=1
-interaction=nonstopmode -halt-on-error -outdir=<isolated baseline build>`.
Record command, git commit, environment/tool versions, elapsed time, PDF/text
hashes, build warnings, and output locations in `build_manifest.json`.
Investigate text or page-count drift before using the build as an editing map.

Initialize the consolidated coverage ledger with
`scripts/scholarly_whole_document_audit.py init` and the literal hierarchy with
`scripts/scholarly_hierarchical_readability.py`. Reconcile compiled labels,
actual page locations, dispatch includes, and rendered unnumbered displays.
Inventory material inline equations, tables, captions, and claims in the same
review record. Do not inherit substantive pass states from the August ledger.

The build's fresh `.aux`, `.toc`, and SyncTeX files must be staged beside the
protected snapshot wrapper, because the inventory reads auxiliaries beside
`--tex`. Maintain the source-path mapping back to the repository. Its inherited
`+18` printed-to-PDF conversion is wrong for this volume, whose numbered body
starts on PDF page 16. Repair that specific mapping using actual PDF page-label
evidence and tests; handle the duplicate cover/body label `1` explicitly.
Verify (1.24) at PDF page 28, (7.5) at page 120, (7.55) at page 128, plus
beginning/middle/end headings before using the inventory as a locator.

Calibrate on Chapters 1 and 7: reproduce the three PI defects and the
nominal/real-cost and utilization-normalization collateral defects. Check the
source's level productivity convention, show the price FOC algebra, and derive
the output-scaled spending term. Before diagnosis is complete, work is read-only
on the manuscript. Calibration supplies the review method, not a scope cap.

Retain actual working for each calibration case: original expression, competing
meanings or omitted assumption, reconstructed calculation, exact source anchor,
and consequential dependents. Include the independently found investment-cost
expansion-point, adjustment-sign, and primitive-versus-scaled-shock defects.
After repair, an independent reviewer must redo the calculation from the revised
PDF. Correctly naming the issue does not pass calibration. Fresh-context
discovery reviewers receive original passages and prerequisites, without the
author's answer key or inherited conversation. This remains development evidence.

## Phase 2 — Complete diagnosis

Review every rendered page in document order in segments of at most six
normal-resolution pages; text extraction assists reading but does not replace
rendered inspection. Preserve segment entry/exit understanding and exact
confusion locations. Review whole-Part coherence and the introduction/conclusion
relationship. Parallel colleagues may inspect source mathematics and bounded
Parts; root integrates boundary knowledge and retains whole-document continuity.

Every displayed equation gets a substantive review of its role, symbols, units,
timing, assumptions, source/version, exact or approximate status, meaning, and
connection to the next result. Nonmechanism support needs a specific reason.
Every nontrivial implication gets a reconstruction: predecessor equations,
substitution/differentiation/expectation/normalization, and the resulting relation.
CAS or small deterministic CPU calculations can check decisive algebra under
declared assumptions; they do not validate the economic model or prose.

Use one issue register with stable IDs, current printed/PDF page, TeX label and
active source path, exact defect, evidence, affected dependents, proposed repair,
and verification status. Record good substantive checks too, without template
sentences or claiming a check not performed. Issue classes: mathematical,
source/factual, missing explanation/notation, and rendering. Mathematical and
comprehension blockers must not be averaged away by style scores.

Sources already in the durable corpus remain the first witnesses. Material
ambiguity triggers exact-source/code inspection and bounded public retrieval
when relevant, with a durable URL/path/hash/access record. Official code is a
witness, not authority over the stated mathematical target. Resolve competing
interpretations explicitly; escalate only a real scientific-direction decision.

Do not copy/edit the release candidate until complete diagnosis is recorded.
Before moving on, verify that no chapter, substantive section, rendered display,
or page is skipped and that every failure has a repair or named unresolved
disposition. A known limitation is not automatically a reason to remove content.

Enumerate the 88 initial six-page segments and split denser segments if needed.
Assign all active heading, equation, and prose IDs to their rendered occurrences;
the earlier inventory's 3,789 prose rows are workload evidence, not completed
reviews. Check a first dense segment for substantive reasoning before scaling.
Each checkpoint records the actual entry/exit understanding, completed
calculations and source anchors, unfinished transition, issue IDs, and next
operation. Copy the preceding exit state into the next entry. Diagnosis may
span contexts; a reset is neither completion nor permission to fabricate coverage.

For every imported equation retain the exact inspected source expression and
local substitutions. At convention boundaries record the actual conversion:
level/log, detrended/trending, real/nominal, percentage/annualized, innovation/
state, primitive/already-scaled shock. Linearizations need an expansion point
and coefficient transformation. A changed definition reopens every consequential
dependent transition and repeated occurrence. Common derivation evidence may
be linked once only after each occurrence's assumptions and reader context are
checked. Unsupported or uninspected steps stay open.

## Phase 3 — Repair the complete manuscript

Copy the source into the new candidate directory, preserving external figure
and bibliography paths. Work in dependency order: definitions and primitives,
derivations, linearization/units, economic interpretations, empirical conclusions,
then typography. Keep the existing main argument unless the diagnosis shows a
specific need to change it. Repair the chapter itself, with source citations and
displayed intermediate steps where necessary; keep operational metadata outside
the reader-facing body.

Build from `docs/AIpostdoc/finalBGS`, with candidate source paths explicitly
rewritten to `release_2026_10_21/source/`; immutable figures can retain their
existing `../literature/` paths. Before substantive editing, build the unchanged
copy and require extracted-text equality with the baseline. Inspect `.fls`:
every mutable TeX input must belong to the candidate tree and every external
image/data/bibliography input must have a manifest path/hash. Copy final logs,
source snapshots, review notes, and required render evidence into the durable
release directory. Temporary caches alone cannot support final acceptance.

The root owns integration. Delegated editors receive nonoverlapping file scopes
or return patches for root to apply. Preserve unrelated work and stop overlapping
edits. Every repaired row names its actual body delta and downstream checks.
Search for all repetitions of changed definitions and formulas, but inspect
context before modifying them. Preserve historical/raw source quotations with
explicit source-typo discussion rather than silently rewriting the source.

Do not assign existing numerical results to a mathematically corrected model
that was not executed. Where a repaired derivation differs from the historical
code branch, preserve the executed branch explicitly and state which results
belong to it. The document repair can correct a derivation and delimit a result;
it cannot imply a simulation, likelihood, or posterior rerun that did not occur.

## Phase 4 — Verify and independently challenge

Build after each coherent repair batch. Inspect the changed rendered pages and
reread the complete affected Part. After every two ordered Parts, reread the
cumulative prefix; record evidence tied to the current source/PDF. Recheck
references, citations, numerical illustrations, dimensions, limiting cases,
shock scales, expectations, and all downstream uses of changed relations.

Separate independent reviewers from the authors of their target changes. A
mathematical reviewer reconstructs the argument and checks source anchors. A
low-context reader receives the repaired report with only its own preceding
context and reports concrete interruption points. Native Codex reviewers may
serve as independent agent witnesses; record that they are not human readers.
Use one initial review and one focused correction review per bounded assignment,
then adjudicate remaining concrete disagreements by source/algebra inspection.
Round counts do not certify acceptance and do not justify abandoning a safe fix.

Every material mathematical repair closes only after an independent witness
checks the repaired relation and all consequential transitions recorded in its
issue row. Independently challenge unchanged conclusion-bearing chains too.
Use fresh context (`fork_turns=none`) for comprehension reviewers; give the
report and its preceding context, not repair notes or an answer key. Record
their prompts and available inputs, distinguishing agent from human judgment.

## Phase 5 — Complete final regression and deliver

Perform a complete continuous read of the final candidate, all Part/cumulative
regressions, and a baseline/candidate preservation comparison. No known
substantive mathematical, source, or comprehension blocker may remain. Check
rendering, tables, figures, captions, references, and notation crosswalks.
Rebind the consolidated ledger to the final source/PDF, and preserve actual
independent review reports. Validators establish coverage/process consistency
only; inspect whether the review text itself supplies real evidence.

Freeze the integrated candidate before final regressions. Preserve the hash
each review actually read; never rewrite historical hashes to imply a reread.
A late substantive edit invalidates affected local/dependent judgments and
the complete-document verdict. Pagination-only changes need remapping/rendering
checks and content-equivalence evidence for carried judgments. Regress ordered
prefixes through Parts 2, 4, 6, 8, and the final odd Part 9, including all front-
and backmatter. Classify every removed/replaced substantive span as retained
elsewhere, corrected with evidence, or unresolved loss; label counts cannot
establish preservation.

Deliver the PDF, buildable source, concise changes/issues record, and build
manifest together. The final record separates (1) mathematical integrity,
(2) source fidelity, (3) reader comprehension, and (4) rendering. It states
what changed, which chapters/pages changed, what is checked, and any uncertainty
that remains in the report's scientific subject. The final PI request concerns
the concrete completed candidate, not permission to continue routine work.
Use `release_candidate_agent_reviewed_human_acceptance_pending` until the PI
supplies the reader/release verdict. Do not silently promote to human accepted.

## Continuation and restart

Continue through all safe ready work. A rejected equation or chapter triggers
repair of that candidate, not abandonment of the program. A context reset is
not a stop: keep the next exact chapter/page/issue frontier in the consolidated
result record. Do not create a new governance ladder. If tools fail, continue
independent source inspection and repair; retry bounded diagnostics when useful.
Stop dependent work only for a real authority/source/scientific decision, an
unsafe overlapping edit, or a genuinely unavailable prerequisite with no safe
alternative. Workload or an arbitrary review-round count is not a blocker.

## Execution log

- 2026-10-21: master program drafted from the reproduced-defect diagnosis.
  Independent plan review pending; no candidate edit has begun.
- Independent reviews found B1–B3 (calibration working, convention mappings,
  independent dependency closure) and C1–C6 (fresh auxiliaries, restart coverage,
  reviewer context, late-edit invalidation, build dependencies, durable evidence).
  Incorporated above. The baseline rebuild completed in 30.6 seconds, 526 pages,
  with extracted text identical to the protected PDF and no unresolved references,
  citations, or duplicate labels. Page-map repair is in progress before Phase 2.
- Continuation checkpoint: the page-label repair and its focused tests passed
  (44 tests). Root has diagnosed PDF1–16,41–115,183–214; independent reports
  cover17–40,116–146,147–182 and331–441. The central215–330 and remaining
  tail442–526 assignments continue in ordered rendered segments. The
  mathematical reviewer stopped at182 with a provider usage-limit error;
  root's183–214 continuation is explicitly author evidence. Subsequently all
  twenty-eight unlabelled display locations were reconciled manually against
  their PDF expressions, and the mathematical reviewer resumed the Chapter7
  derivation supplement. Mapping is complete; substantive diagnosis continues.
  Manuscript sources and the August PDF are unchanged. Complete and reconcile
  diagnosis before making the candidate copy; do not mistake this checkpoint
  or the mapping tests for a reader-facing repair.

## Delivery outcome — 2026-10-22

The corrected integrated_v11 candidate and verified source archive are delivered
under `docs/AIpostdoc/finalBGS/release_2026_10_21/`. See `release_result.md`,
`build_manifest.json` and `reviews/final_review_index.md/json` there. The PDF is
549 pages, SHA256
`dfd10087ef7dd7aced5763678ce002520173c16f9dd19a08a944975b7e0a8ce5`.
All identified manuscript findings have explicit current dispositions, including
false-positive withdrawals. All three PI examples are repaired.

The actual final method was a complete rendered reading of frozen v9, followed
by actual checks of every changed v10/v11 page, exact unchanged-content/raster
carries, and explicit checks of shifted folios and navigation. Part and ordered
prefix syntheses through 2, 4, 6, 8, 9 are in the final index. Source preservation
and the independent extracted-package build also pass their stated checks.
No old review hash was rewritten to imply a new reading.

Execution limitation: the original universal per-equation rubric and separately
recorded exact-source/substitution requirement are not completed. The historical
formal ledger remains incomplete. The final-v11 document was not literally
reread end to end after the small final corrections; the actual evidence method
is recorded above. Some tail entry states were paraphrased rather than copied
verbatim. These are disclosed deviations from this program's stronger original
requirements, not claimed passes or a new human waiver.

The resulting status is
`release_candidate_agent_reviewed_human_acceptance_pending`, not an error-free
or exhaustive-audit certificate. This delivery completes the concrete candidate
and manuscript build package; it does not claim literal fulfillment of every
original formal obligation. Human release acceptance remains open.

## Chapters 18–19 revision — 2026-10-22

The user's next reading found that the two issue chapters did not make the
problems and required changes sufficiently clear. Their manuscript bodies now
state the faulty equation or observed failure, derive or specify the remedy,
and distinguish completed local repair from proposed economic-model work.
The new integrated_v16 full PDF has 554 pages and SHA256
`b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0`.
Fresh dated deliveries preserve v11:
`bgs_release_candidate_2026_10_22.pdf`,
`bgs_chapters_18_19_2026_10_22.pdf`, and
`bgs_release_source_2026_10_22.tar.gz` in the release directory.

Chapter 18 now occupies PDF348–362 and Chapter 19 PDF363–372. Changes also
include Part V's opening and a narrow dependent bond-return paragraph at
PDF314. Independent review found and triggered repair of a mistaken transfer
from today's realized return to next period's expected spread. The focused
follow-up checked that correction, the explicit C.57 h×gamma versus h/gamma
source distinction, the named D38/D140 runtime details and the rendered delta;
it gives a bounded pass with no remaining identified local blocker.

The 27-page excerpt includes the Part opening, preserves printed page labels
and remaps navigation. A clean extraction of the source archive reproduces all
554 page texts, 72-dpi page rasters and navigation. Against v11, 522 body-text
and cropped-raster pages are identical; the 32 changed/reflowed pages were
covered by actual rendered reading and final-version carry checks. Exactly
four source inputs changed and no labels were removed. The consolidated scope,
preflight, scientific distinctions, review findings, commands and decision
tables are in `revisions/chapters_18_19_2026_10_22/plan_and_result.md`; the
dated revision manifest binds the delivered files and evidence.

This is a concrete chapter-comprehension repair. It does not turn historical
calculations into runs of a corrected model, complete the original universal
equation/source audit, or supply human acceptance. The release status remains
`release_candidate_agent_reviewed_human_acceptance_pending`.

## Whole-monograph revision — 2026-10-22

The user subsequently requested linear teaching, decompression, local
reminders and a whole-document review against `~/python/claudecodex/policies`.
That scope produced actual source changes in 22 files, continuous rendered
baseline and revised-v3 readings, independent reviews of foundations, central
chapters and the tail, and separate checks of new mathematics and final
corrections. The integrated final candidate is `monograph_v7`, 529 pages,
SHA256 `75986b7f9a149f68f8e670cabea61106e655e25502f77251055a4149d68a2578`.
The reduction from 554 pages reflects consolidation of duplicate full lessons;
the retained lessons have additional algebra and locally repeated premises.

The current files are `bgs_monograph_candidate_2026_10_22.pdf` and
`bgs_monograph_source_2026_10_22_v7.tar.gz` in the release directory.
`revisions/monograph_2026_10_22/result_and_review.md` records the chapter
changes, policy review, actual reading coverage, preservation dispositions,
independent package rebuild and remaining limits. All original delivery
files remain. This completes the concrete revision and package for review;
it does not convert the incomplete original equation/source rubric,
whole-corpus literature obligations or human acceptance into passes.
