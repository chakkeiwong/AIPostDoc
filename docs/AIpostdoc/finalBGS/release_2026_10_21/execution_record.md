# Delivered state — 2026-10-22

The final deliverables are `bgs_release_candidate_2026_10_21.pdf` and
`bgs_release_source_2026_10_21.tar.gz`. Current status:
`release_candidate_agent_reviewed_human_acceptance_pending`.
See [release_result.md](release_result.md) and [build_manifest.json](build_manifest.json).

Frozen integrated_v11 has 549 pages and SHA256
`dfd10087ef7dd7aced5763678ce002520173c16f9dd19a08a944975b7e0a8ce5`.
The final v10/v11 corrections have current actual rendered reviews and explicit
unchanged-page carries. Every known named manuscript finding is resolved or
withdrawn. The protected August inputs remain unchanged.

Actual package commands:

```bash
python3 docs/AIpostdoc/finalBGS/release_2026_10_21/review_tools/package_source.py --tag integrated_v11 --staging /tmp/bgs_release_2026_10_21/source_package_v11 --archive /tmp/bgs_release_2026_10_21/bgs_release_source_v11.tar.gz
python3 docs/AIpostdoc/finalBGS/release_2026_10_21/review_tools/verify_source_package.py --tag integrated_v11 --archive /tmp/bgs_release_2026_10_21/bgs_release_source_v11.tar.gz --extract-to /tmp/bgs_document_independent_cleanbuild_v11_attempt2 --attempt 2
```

Both succeeded. The clean build matches 549 page texts, 549 full-page 72 dpi rasters
and PDF navigation. All project inputs resolve inside the extracted bundle
and match its hashes. Its first verifier attempt is retained as an environment
allowlist failure; the actual TinyTeX root was then explicitly declared.

Final skeptical audit: preserve the true baseline and old review bindings;
count actual read pages separately from exact carries; verify shifted folios;
retain historical-model identities; inspect preservation spans; compare a
clean archive build; disclose unperformed universal rubric/source-reconstruction
obligations. Those checks support a candidate delivery, not error-free science
or human acceptance. No new model or sampler run was performed.

The following entries are historical execution checkpoints and are superseded
for current delivery status by this section and the linked result.

---

# BGS release execution record

## Final continuous-read repair preflight

The frozen integrated_v9 candidate is 548 pages, SHA256
`4edca1abef181e1da40126b9ac4f1bfd61d328806a39c13e954ff7c9d06d6db4`.
The final read found local notation, reference and summary inconsistencies.
Root completed pages193–345; independent readers cover the rest. Their actual
hashes and individual page records remain unchanged after the next repair.

Skeptical preflight passes for a focused final batch: the baseline is the
frozen v9 source, not a temporary build; every change has an identified passage
and source/derivation; historical computations retain their executed equations.
The equality-slack convention comes from the already stated Boehl spell rule;
generic expository inequalities will follow it, while historical non-strict
selector tests retain their original tolerances. Gaussian-variance improvement
is local, not monotonic. Conditional Kalman covariance uses random variables,
not their predicted means. Official and working-paper C.25/C.77 both omit a
deposit-return factor. RF04's suspected household weight is a false positive:
the frozen source and sharper render already show K_h/K, so it is retained.

Pass criteria are corrected same-artifact passages, independent targeted
derivation/source review, clean build, affected/dependent rendered review and
explicit equivalence for carried pages. A failed check triggers repair. No
build, page count or review index certifies the scientific model or human
readability; no new numerical experiment or external publication is included.

## Diagnosis to repair transition

The baseline is the526-page August PDF bound in build_manifest.json. All pages
have been inspected in the ordered root and independent review reports; the
central review has now reached330 and the late review526. Consolidation records
199 named findings, including duplicates and related occurrences. Source and
sharper-render supplements resolve several preliminary interpretations. The
predictive-mean subscript in original(2.11) was a false alarm and stays unchanged.

The program and two independent challenges are recorded in program_review.md.
The skeptical preflight for editing passes: edits target compiled active inputs,
the original is protected, historical numerical results retain their executed
model identity, and mathematical corrections do not imply fresh simulations.
No model/data changes or new scientific runs are authorized by these repairs.

Diagnosis is sufficient to begin the planned manuscript repairs. This is not an
acceptance of the source or a successful whole-document validator verdict: the
formal inventory still has unfilled per-unit fields, and the substantive page
records must be reconciled with the final regression. Those fields must not be
filled with generic pass language. Final acceptance remains blocked until actual
repairs, independent checks, current regressions, and evidence reconciliation.

The next discriminating check is unchanged-copy text equivalence and compiled
input isolation. Failure reopens the copy, not the source mathematics.

## Unchanged-copy check

The separate copy builds to526pages with identical pdftotext-layout output.
Every compiled project TeX input is in the candidate tree; no original mutable
source leaks remain. Paths and hashes are in build_evidence/unchanged_copy_equivalence.json.
The candidate is now open for the assigned, nonoverlapping repairs.

## Integrated repair checkpoint

This earlier checkpoint is retained as history; the current frontier follows
below.

The root's Chapters1–5 and12–13 repairs are applied, including the missing
Calvo product derivative, feasible bank tutorial, nominal/real cost distinction,
growth and shock normalizations, conditional discounting, liquidity fixed-point
separation, filter assumptions, and corrected measurement units. The root repair
record names the findings and actual deltas. Independent colleagues are finishing
Chapters6–11,14–17, and18–30/concordances in their assigned source scopes.

An interim integrated build in the late reviewer's temporary directory produced
540 pages. It was not a frozen candidate: later edits and repairs were still
being saved. Its missing liquidity cross-reference was supplied; root display
overflows were split. A new integrated build, independent review of the changed
relations, full rendered regression, preservation accounting, and ledger
reconciliation remain required. Twelve selected deterministic algebra checks
pass; no new economic simulation, likelihood, or posterior run has occurred.

## Current execution: 2026-10-22, integrated_v5

The complete source is frozen and builds to548 pages, SHA256
`9e90c2bb4b516d79afc7b775f521393c85ce942612a6c1ed51ae55194e074ffb`.
The build exits0 with no overfull boxes or unresolved references/citations.
Its 16 underfull boxes are layout diagnostics requiring rendered judgment.
The immutable source/PDF/log/auxiliary snapshot is in
`build_evidence/integrated_v5/`. All original August files remain protected.

The preceding integrated_v4 received continuous independent reviews across
the opening, foundations, central reconstruction and late evidence chapters.
The remaining late review is finishing its last pages. All confirmed RC/RR
source corrections from those reviews are applied; the math reviewer has
independently checked18 additional exact relations and source conventions.
The reviewer_validation_v5 build was an intermediate549-page verification,
not this548-page integrated target; neither historical hash is overwritten.

Skeptical preflight for final regression passes: each review retains its
actual target, content-equivalence mapping may carry only unchanged content,
all altered relations and their dependents reopen, and no build or equation
count substitutes for the independent rendered judgment. A new low-context
reader has the PDF and its own preceding context, without repair notes.

Next: finish independent late reading, verify changed/current rendered pages,
complete ordered Part and cumulative regressions, reconcile findings using
specific repair/review evidence, investigate the baseline preservation diff,
and package a reproducible candidate. Formal per-unit blanks must not be
converted into generic pass assertions. Human release acceptance remains
pending and no new model/sampler run has occurred.
