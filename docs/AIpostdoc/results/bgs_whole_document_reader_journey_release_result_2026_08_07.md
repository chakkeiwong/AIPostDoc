# BGS Whole-Document Reader-Journey Release

Date: 2026-08-07

## Decision

The complete BGS monograph now has a sendable whole-document release
candidate. The candidate extends the repaired opening and Chapter 1 route
through the complete 523-page artifact, with cumulative handoffs, an explicit
computational evidence order, secondary captions, and a conclusion that pays
off the opening puzzle. The release status is:

`release_candidate_independent_human_verdict_pending`

This is an author-repaired and author-regressed candidate. It is not a claim
that the document is pleasurable, mathematically certified, source-perfect,
an exact replication, or accepted by the PI or an independent human reader.

## Release Artifacts

| Artifact | Path | SHA-256 / status |
|---|---|---|
| Candidate PDF | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07.pdf` | `d7476108aa741d65b0dfc17e9165f8fcff072a0f6df464848fd6c2fad573220b` |
| Candidate wrapper TeX | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07.tex` | `84128ab8ea549cfb423c7b10c0cea366c61d19515c2a712cfd312ada1ee24dc9` |
| Candidate main body | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07/bgs_forensic_opening_repaired_main.tex` | `42d6f2cdb7e867fe510ae52f5cc569c41127a457563e4af6f45e648cc868d91f` |
| Protected comparator PDF | `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_r2_2026_08_06.pdf` | `7cfc1ccb594278b416e8775493d2e20cdf454e8deb4807b27bdcab8e619f9b12` |
| Protected comparator wrapper TeX | `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_r2_2026_08_06.tex` | `298f0e0bd000ef50682747581e1827b4501402a2481f7fde54e032b37c002729` |
| Release QA manifest | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_audit_2026_08_07/release_qa_manifest_2026_08_07.json` | hash-bound to candidate |
| Whole-document ledger | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_audit_2026_08_07/whole_document_audit_release_candidate_final.json` | validator accepted |
| Hierarchy ledger | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_audit_2026_08_07/hierarchy_release_candidate_final.json` | validator accepted |
| Bounded model-review record | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_audit_2026_08_07/cold_read_results_2026_08_07.md` | all three packets `AGREE`; human review pending |

The protected comparator was not edited. The candidate contains no references
to the old `r2_2026_08_06` or `restart_v7` namespaces.

## Reader-Facing Delta

The repair changes the route through the existing material rather than changing
the scientific target. It:

- carries a live question across Part and chapter boundaries, so model grammar,
  canonical mechanisms, BGS reconstruction, source/code diagnosis,
  computational evidence, unresolved gaps, and the conclusion accumulate;
- explains why the candidate-model Part follows the holder, pricing, macro, and
  lower-bound foundations;
- separates source ambiguity, software behavior, likelihood evidence,
  posterior/output evidence, and exact-regime validity;
- labels source-led and computational material as lookup layers inside the
  argument, not as unexplained restarts;
- makes captions visibly secondary and moves substantive interpretations into
  body prose; and
- removes a redundant computational mini-preface that interrupted the route
  and created an almost-empty page.

The candidate preserves the comparator's substantive inventory:

| Preserved item | Comparator | Candidate |
|---|---:|---:|
| Labels | 273 | 273 |
| Citation commands | 12 | 12 |
| Display environments in main body | 275 | 275 |
| Ordinary figures | 27 | 27 |
| Placed analytical visuals | 95 | 95 |

The candidate has 523 PDF pages versus 524 for the comparator. Page count is
descriptive; it is not a readability metric.

The QA manifest also performs an exact source-tree fidelity comparison after
normalizing only the two namespace names. Across 46 shared TeX files, labels,
citation commands, figure paths, visual IDs, and the 1,496 extracted display
bodies have identical multisets. The remaining source delta is therefore
reader-facing route prose and caption styling, not an untracked mathematical
or source-object rewrite.

The hierarchy sidecar was regenerated from the current parser after repairing
visible-ancestor remapping: starred or archived source headings may remain
source evidence, but visible units and displays now point only to the nearest
visible ancestor or the `document` root. The final hierarchy has zero unknown
parent links. A focused regression test reproduces this case, and the
scholarly harness now reports 35 passing tests.

## Four Ledgers

### Reader Comprehension

Status: `author_repaired_and_regressed_independent_reader_pending`.

The whole-document ledger covers 404 visible TOC units and 1,357 displayed
equation nodes. It records the target reader, entry belief, open question,
belief update, exit question, unit anti-local tests, equation roles, Part
regressions, ordered cumulative regressions, and a complete-document
regression. The final ledger reports five diagnosed route failures, each mapped
to a reader-facing TeX repair, with zero unresolved findings after repair.

Thirty-one predeclared pages were inspected at 120 dpi across the opening,
major transitions, evidence, conclusion, and reference guide. A full normal-
resolution render contains 523 pages. The hierarchy ledger resolves 1,762 nodes:
8 Parts, 33 chapters, 232 argument sections, 131 support sections, and 1,357 equation nodes.

These records establish exhaustive author-side process evidence. They do not
replace a human reading the complete document. The next reader should report
where the argument stops, restarts, or requires the source or archive to be
opened.

### Mathematical Integrity

The repair mandate preserved equations, labels, numerical values, timing,
assumptions, and scientific conclusions. The equation ledger classifies all 1,357
displays as mechanism-bearing or non-mechanism support and records the
surrounding role, definitions/timing, assumptions, plain-language meaning,
what the display establishes and cannot establish, source anchor, and next
connection.

The build produced no fatal errors, undefined references, or undefined
citations. This is a source/build and equation-exposition check, not an
independent rederivation of every BGS equation or a certification of the full
published equilibrium object.

### Source Fidelity

The candidate and comparator have identical counts for labels, citation
commands, display environments, figures, and placed visuals. The repair keeps
source results, local inferences, software observations, empirical evidence,
and unresolved questions distinct. Captions were screened for substantive
claims; three lexical candidates were inspected in context, and each result is
also stated in the body rather than being caption-only.

No claim of exact full-path BGS replication is made. Code behavior and replay,
likelihood, posterior/output, and regime-validity evidence remain bounded to
their named targets.

### Typography And Rendering

The candidate was built twice with:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_reader_journey_release_candidate_2026_08_07.tex
```

The first build succeeded; the second reported all targets up to date. The PDF
has 523 pages at letter size. The rendered sample pages all exist and have
recorded hashes. Two inherited overfull boxes, ordinary underfull boxes, and
seven hyperref diagnostics remain in the log. They are not newly introduced
route failures, but a human should report any page that is clipped, too dense,
or visually ambiguous during the read.

## Bounded Review Witness

Claude was used only as a read-only, fixed-scope review witness. It did not edit
the workspace, run experiments, or authorize release. Three self-contained
packets returned `VERDICT: AGREE`:

- opening and causal spine;
- reconstruction and evidence spine; and
- conclusion and archive boundary, after a packet was repaired to include the
  exact conclusion text.

The initial conclusion `REVISE` was a packet defect, not a manuscript verdict;
the rerun returned `AGREE`. These probes are explanatory evidence only and do
not satisfy independent human acceptance.

## Decision And Evidence Status

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
|---|---|---|---|---|---|
| Send candidate for colleague reading | Whole artifact has a real reader-facing delta and current regressions | Build, fidelity-count, ledger, and rendered-sample vetoes clear | Whether a human can follow the full cumulative route without reconstruction | Send the PDF with the colleague note and request exact interruption points | Human pleasure, exact replication, mathematical truth, PI acceptance |

| Evidence class | Status |
|---|---|
| Hard veto screen | Pass for the recorded build, hash, fidelity, ledger, and rendered-sample checks |
| Statistically supported ranking | Not applicable; this is not a stochastic comparison |
| Descriptive differences | 523 candidate pages versus 524 comparator pages; caption hierarchy and transitions changed |
| Default-readiness | Not claimed; this is a dated release candidate |
| Human acceptance | Pending independent colleague and PI verdicts |

## Run Manifest

| Field | Value |
|---|---|
| Git commit observed | `6a47cd592b1fea00ecc0e076eab50101c45922c5` |
| Environment | Local CPU-only LaTeX, PDF, text, and render diagnostics |
| Comparator | `r2_2026_08_06`, hashes recorded above |
| Random seeds | `N/A`; deterministic artifact checks |
| Build command | `latexmk -pdf -interaction=nonstopmode -halt-on-error ...` |
| Plan | `docs/plans/bgs_whole_document_reader_journey_release_2026_08_07.md` |
| Audit directory | `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_audit_2026_08_07/` |
| Human status | `release_candidate_independent_human_verdict_pending` |

## Nonclaims

This release does not establish human pleasure or acceptance, mathematical truth
beyond the recorded source/equation checks, source perfection, full exact BGS
replication, posterior convergence for a different target surface, PI
acceptance, literature-survey completion, or product readiness.
