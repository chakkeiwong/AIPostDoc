# Independent coverage and execution review

Date: 2026-10-21 (Asia/Hong_Kong). Reviewer: native Codex colleague,
`coverage_plan_review`, independent of program authorship. This is a read-only
program review; it makes no manuscript-correctness or whole-document-reading
claim.

Reviewed program: `docs/plans/bgs_document_release_master_program_2026_10_21.md`,
SHA-256 `c741a70dce5e93014588ddbb2488be12819cfec1aec1f97ed924287c407d3632`.
Verdict: **revise before Phase 2; Phase 1 preparation may continue**. The scope
and release vetoes are appropriate, but the draft leaves concrete mechanisms
for fresh mappings, restart, independent-reader context, evidence retention,
and final review invalidation underspecified. These repairs do not require a
new controller or a new scientific experiment.

## Evidence inspected

I read the master program, prior diagnostic plan, the readability skill and its
three reader/equation/rendering references, relevant mission-control files,
the source wrapper, source include/dispatch paths, and the inventory and
validation routines in `scripts/scholarly_whole_document_audit.py`. Both
required mission validators completed with `accepted: true`; that is structural
evidence only. I inspected the old ledger's first and final reading segments,
inventory sizes, source/PDF bindings, and regression structure. I rendered
pages 1, 4, 300, and 526 of the PI PDF at 122.4 dpi and visually inspected pages
4, 300, and 526. Page 300 was useful because it contains numbered and unnumbered
mathematics, a derivation, a numerical illustration, and a section transition
on one page. This is a small diagnostic sample, not continuous manuscript
coverage.

The baseline has 526 pages. The previous ledger contains 809 structural units,
1,394 displayed-equation entries, **3,789 prose entries**, 88 reading segments,
nine Part regressions, and five cumulative regressions. These are workload and
navigation observations, not validated counts for a newly generated inventory.

## Required program repairs

| ID | Concrete defect and consequence | Smallest repair and pass condition |
| --- | --- | --- |
| C1 | Phase 1 combines an isolated `-outdir` build with an unspecified inventory command. `_inventory`, lines 853–862 of the current audit script, reads `.toc` and `.aux` beside `--tex`; only SyncTeX has an override. Running `init` against the original wrapper therefore ignores the fresh isolated auxiliaries and can recreate stale page/heading mappings. | State the exact staging/invocation. Put the fresh `.aux`, `.toc`, and `.synctex.gz` beside the protected snapshot wrapper, retain identical source bytes, and bind a source-path map back to the repository. Inspect known equation positions and beginning/middle/end headings. Root has proposed this concrete repair during review; record it in the program and manifest before accepting the inventory. |
| C2 | The program forbids all candidate copying/editing until complete diagnosis, but does not turn the 526-page diagnosis into restartable assignments. A generic “next chapter/page/issue” is not enough to recover which algebra, source checks, and prose blocks remain unfinished within a segment. The old record illustrates the failure: its first segment says “What concrete object or evidence must pages 1-6 establish…” and its last asks what follows page 526. These phrases record no actual reader understanding. | Enumerate the initial 88 ordered segments, allow denser segments to split into fewer pages, and assign every active equation/prose/heading ID to a segment. Each completed segment records actual entry knowledge, concrete results learned, exact confusion or verified transition anchors, unresolved source checks, and exit knowledge. At reset preserve the last completed segment, next page, current unfinished equation/transition, open scientific questions, source anchors already checked, and pending independent reviews. Leave unfinished work explicitly pending. Sample a completed dense six-page segment before scaling. |
| C3 | “Low-context reader” and “independent reviewer” are not operationally distinguished from a full-history child agent that has seen the diagnosis and repairs. Reviewers told all five calibration defects can reproduce them without testing defect discovery. | Run the detection calibration and final comprehension assignments with fresh context, no inherited conversation/diagnostic answer key, no author-written solutions, and no source notes that supply omitted steps. Give the reader the report's actual preceding text and explicit prerequisites. Ask task-specific questions frozen before repairs. Mathematical reviewers may inspect sources; they are a different role. Record actual prompts and accessible files. Known cases remain development calibration, never held-out evidence. |
| C4 | The final instruction to “rebind” the ledger is ambiguous. Replacing a PDF hash in a record cannot make earlier reading current, especially when source files are included repeatedly under different dispatch flags and new derivations shift pagination. | Freeze the integrated candidate before final Part/cumulative/full-document passes. Preserve the hash each review actually read. A late substantive edit invalidates the affected local and downstream reviews and the final whole-document verdict; a pagination-only change requires remapping and rendering checks, with content-equivalence evidence for carried judgments. Never globally rewrite old evidence hashes. The final record must name any carried judgments and why they still apply. |
| C5 | “Copy the source…preserving external figure and bibliography paths” is not yet an executable packaging rule. The active main file contains hard-coded `bgs_reader_journey_transition_repair_2026_08_09/...` inputs, while figures use `../literature/...`. Adding a release subdirectory changes the latter's meaning. An apparently successful build could also read old TeX inadvertently. | Specify a candidate build working directory and relative-path rewrite or dependency arrangement. Use the build `.fls` to inventory actual TeX, bibliography, image, and other local inputs. Build the unchanged copy and compare its extracted text before manuscript edits. Verify every mutable TeX input belongs to the candidate tree and every external immutable dependency has a path/hash in the manifest. A clean rebuild from the documented location is the package test. |
| C6 | Temporary baseline, render caches, and build outputs are all assigned to `/tmp`, but the audit validator requires evidence paths to exist. Losing `/tmp` can remove the protected baseline and the only record of the reviewed rendering, invalidating restart and review. | Keep render caches temporary, but retain durable baseline source/PDF identity and source snapshots or a recoverable repository binding, final build log/input manifest, segment notes, source evidence, and final PDF in the release directory. Record the deterministic render command and PDF hash. Before final delivery, move required image evidence into the durable package or explicitly make the evidence reconstruction/validation path reproducible. Never depend on an unmentioned `/tmp` lifetime. |

The reviewer is **not** asking to waive complete diagnosis before edits. That
ordering is explicit in the applied readability skill. It is executable as a
multi-context staged program when the actual read and unresolved mathematics
survive resets. It is not executable honestly as a claim that one automated
ledger-generation command has diagnosed the report. The program should state
that diagnosis may span many contexts and that a context limit is a restart
point rather than completion or a reason to fabricate coverage.

## Coverage mechanics worth making explicit

The prose-review schema requires five substantive fields for each of the old
3,789 prose blocks, in addition to heading, equation, and segment records. The
program currently mentions only the 809/1,394 counts. This is a material hidden
workload. Reconcile the new rendered inventory before accepting those counts;
then preserve concise, specific evidence rather than generating stock prose
to fill fields. A proof or derivation may serve several repeated occurrences
only when its common mathematics and each occurrence's local assumptions and
reader prerequisites have been checked. Link the proof once and retain the
occurrence-specific differences. A generic assurance beside 5,992 entries is
not an exhaustive mathematical review.

The minimum useful restart row is:

```text
artifact/source/auxiliary hashes; ordered segment and PDF pages;
actual last exit state; next entry state copied exactly;
active heading/equation/prose IDs; checks completed and precise evidence;
unresolved transition/source obligations; issue IDs and affected dependents;
reviewer role and context; next exact operation.
```

This can live in the existing consolidated record. No new runtime or schema
family is needed. On restart, verify hashes, reopen the last relevant rendered
page and unresolved local derivation, then continue. Do not blindly regenerate
IDs or overwrite completed judgments. Root must reconcile each delegated
assignment's entry/exit state against the actual continuous read; disjoint
Part assignments do not by themselves prove continuity.

For the final nine-Part structure, the current validator expects cumulative
regressions through Parts 2, 4, 6, 8, **and 9**. The program should say that the
last odd Part is included, as well as frontmatter and backmatter. Regenerate
the actual Part ordering from the new build. The continuous final read includes
bibliography, captions, tables, footnotes, headings, unnumbered displays, and
notation guides; these cannot be exempted because the prominent errors were
in numbered equations.

## Preservation and false-completion checks

The preservation review should classify every removed or replaced substantive
source span as retained elsewhere, corrected with evidence, or an unresolved
loss. Equation-label counts alone miss changed terms, cancelled assumptions,
and unnumbered equations. Compare active body text, equations, citations,
figure/table content and captions, and substantive qualifications. Do not
preserve a mathematically wrong sentence merely to make a textual diff small;
record its correction and check consequences. An archived source quotation
may remain wrong only when its quoted status and the correction are explicit.

The old first/last segment summaries show why the anti-template requirement
needs human judgment at the first completed batch. The script rejects certain
known regular expressions and exact duplication, but a new stock phrase with a
page number can still pass. A substantive segment record should let another
reviewer reconstruct what the reader learned and what failed without being
told to trust adjacent prose. For page 300, for example, a useful record would
identify the bond payoff's denominator, the first-order cancellation of the
steady-state terms, the distinct coupon and capital-quality notation, and the
shift from positive-stock log changes to zero-baseline liquidity levels. This
example identifies the required kind of evidence; it is not a full integrity
verdict on that page.

The release-status distinction is sound: agent review can produce a completed
candidate for PI acceptance; it cannot certify human comprehension or guarantee
the absence of every possible error. No new experiments or scope promotion are
needed merely to correct exposition and algebra. If a correction reveals that
an empirical conclusion is unsupported, report the exact dependent claim and
evidence gap; do not manufacture experiments or silently soften the scientific
verdict.

## Follow-up pass condition

I can clear the program for execution once C1–C6 are concretely incorporated,
the first diagnostic segment has an executable evidence/checkpoint convention,
and the final regression rule prohibits hash-only rebinding. Full diagnosis,
manuscript repair, and release acceptance remain future work. This review does
not close them.

## Focused mapping repair preflight

During Phase 1 root reproduced a second mapping error: `_printed_to_physical`
hard-codes an 18-page offset for PDFs longer than 100 pages. The exact August
PDF has labels `1` on its cover, Roman `i`–`xiv` beginning at physical page 2,
and Arabic body page `1` beginning at physical page 16. Thus the body offset is
15, and printed `1` is ambiguous without a destination. This is an engineering
defect, not a manuscript defect. The fixture currently hard-codes the wrong
long-document behavior.

Authorized focused repair: change only the existing audit script and its test
module. Read PDF page labels and named destinations, parse destinations from
the corresponding `.aux`/`.toc`, and reject unresolved or ambiguous printed
labels rather than infer a constant offset. For unlabeled displays use bounded
source-line SyncTeX evidence when available; report any residual unmapped or
ambiguous displays rather than guessing. A one-page synthetic harness fixture
may resolve printed `1` to physical `1`; that unambiguous special case is not a
general no-frontmatter assumption.

Skeptical audit: pass for this narrow diagnostic. The exact comparator is the
rendered baseline and its fresh compiled metadata. Required checks are
equations 1.24 → PDF 28, 7.5 → 120, and 7.55 → 128, duplicate printed `1`
resolution through actual destinations, beginning/middle/end headings, and a
meaningful variable-frontmatter fixture. A PDF missing page labels is not
permission to reinstate a hidden offset. Successful mapping does not establish
review coverage, mathematical correctness, or reader comprehension.

## Focused follow-up and implemented mapping repair

Reviewed amended program SHA-256
`f0238a73e0bdf06fc516a51a63b06704765d66ca28e97c5e7389d82b3aa2b96d`.
C1–C6 are now concretely incorporated. **Program review passes for continued
execution.** The first dense segment's substantive evidence, pending page-map
reconciliation, and final independent/human decisions remain execution duties;
this approval does not claim they have occurred.

Under root's subsequent focused assignment I edited only the existing audit
script and its test module, in addition to this review. There were no manuscript
edits. The mapping now reads actual PDF page labels and named destinations via
optional PyMuPDF, uses `.toc`/`.aux` destinations to disambiguate repeated
printed numbers, and raises a clear error instead of assuming an offset when
metadata cannot identify a printed page. A PDF with no page-label tree may use
an exact named destination; the one-page synthetic fixture may use its sole
page. No dependency was installed.

One genuine metadata nuance appeared during the diagnostic: the label
`part:reader-bgs-issues` reports printed page 317, but inherits `part.5`'s
destination at printed 316. A label placed after a heading's page break can
legitimately have this pattern. Therefore a unique actual printed-page match
controls a label's location; a destination resolves duplicate printed labels.
The Part heading itself is correctly located by its `.toc` printed page 316.
This behavior is tested and is not permission to ignore stale auxiliary files.

Tests run:

```text
python3 -m pytest tests/scholarly_harness/test_whole_document_audit.py tests/scholarly_harness/test_hierarchical_readability.py -q
44 passed in 0.84s
git diff --check
passed
```

The meaningful PDF fixtures vary the body start across offsets 4, 15, and 18,
retain duplicate cover/body label `1`, and resolve that ambiguity through real
PDF named destinations. Other checks reject unknown/ambiguous printed labels,
exercise the no-label destination fallback, preserve the post-heading label
case, map an unnumbered display from its actual SyncTeX source lines, and keep
multiple SyncTeX candidates unresolved.

I regenerated the protected baseline inventory with the fresh staged
auxiliaries and exact PI PDF. All 1,234 auxiliary labels resolved. The inventory
still contains 809 units, 1,394 equations, and 3,789 prose blocks; a changed
count was not the objective. Verified anchors are:

| Anchor | Actual PDF page | Repaired inventory page |
| --- | --- | --- |
| Reset-price FOC (1.24) | 28 | 28 |
| SW production (7.5) | 120 | 120 |
| SW spending process (7.55) | 128 | 128 |
| Unnumbered hats display after (7.55) | 128 | 128 |
| Opening introduction | 2 | 2 |
| Coherence Rules That The Delta Must Preserve | 309 | 309 |
| Final Scalar Spell Check In Boehl Notation heading | 523 | 523 |

The beginning, middle, and final heading checks agree with PDF bookmarks.
Unnumbered-display mapping uses source lines within each display and ordered
parent/neighbor equation bounds. It resolves 408 of the 436 unlabeled displays.
**Twenty-eight remain unresolved**: 25 have two adjacent candidate pages and
three have no surviving exact source-line candidate. Each retains `page: null`
and its candidates in the inventory. Some two-page cases may be page-break
box bookkeeping; they require rendered inspection. No nearest-line or first-
candidate guess was substituted. Full page assignment is therefore still
pending for these displays and must precede exhaustive-coverage claims.

The diagnostic inventory is at
`/tmp/bgs_release_2026_10_21/page_mapping_repaired_inventory.json`; root should
regenerate its consolidated durable inventory using the repaired tool, then
resolve remaining page witnesses in the normal reading workflow. Source-file
SyncTeX lookup still uses basenames, inherited from the original tool; this
baseline's included TeX basenames are distinct. This repair does not claim
support for ambiguous same-basename source trees or arbitrary TeX semantics.

Tool source SHA-256:
`b8651edf7ad0dceed18a12ed211d06cfa320a79e34f0827bd3c68f8da9cbb494`.
Test source SHA-256:
`a933c9074064425edb609a6dfb304840354131c96741b5c915192730cd1ce40d`.

Engineering verdict: the reproduced offset defect is fixed and targeted tests
pass. Mathematical/source/readability verdict: unchanged and still to be
established by manuscript diagnosis and repair. The strongest remaining
alternative explanation for a wrong locator is ambiguous SyncTeX expansion or
stale compilation metadata, so exact build binding and rendered cross-checks
remain required.
