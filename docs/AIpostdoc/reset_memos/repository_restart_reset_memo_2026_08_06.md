# Repository Restart Reset Memo

Date: 2026-08-06

Status: `restart_ready_claim_boundaries_preserved`

## Purpose

This memo closes the current shared-worktree accumulation into one Git
snapshot. It records which generated outputs remain local, which artifacts are
tracked because later claims depend on them, and where a fresh session should
restart. It does not promote any scholarly, scientific, product, or readability
claim.

## Governing State

The repository mission-control files remain authoritative. Their structural
validators pass, but the validators do not establish substantive progress.

- AI Junior PI remains at `R1_HUMAN_READABLE_LITERATURE_SURVEY`, with the
  industry-DSGE M17 candidate pending an independent low-context reader and PI
  whole-report verdict. The no-build gate remains active.
- Scholarly readability remains at `SR_M5_LONG_HORIZON_CLOSURE_DECISION`.
  Human reader judgment is still required; compilation and author-side audits
  cannot supply it.
- Audit-Replicate Milestone 20 remains closed with limits and has no automatic
  successor. A new architecture scope is required before that lane resumes.

The later BGS and Maliar files captured in this snapshot are bounded scholarly
experiments. They do not silently replace those mission-control frontiers.

## Captured BGS State

The latest BGS candidate is the 522-page August 6 successor:

- entry source: `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06.tex`;
- forensic source: `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06/`;
- technical source: `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_successor_2026_08_06/`;
- rendered candidate: `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06.pdf`;
- result: `docs/AIpostdoc/results/bgs_whole_document_natural_prose_successor_repair_2026_08_06.md`.

The protected August 1 technical comparator and August 2 forensic baseline are
also tracked because the August 2 and August 6 result records depend on their
source and PDF hashes. The compact final v7 evidence retained in Git is the
authoritative manifest, baseline ledger and inventory summary, frozen repair
map, diagnosis-freeze memo, and successor page diagnostics under
`docs/AIpostdoc/finalBGS/bgs_whole_document_natural_prose_audit_2026_08_02/restart_v7/`.

The hundreds of v3-v7 per-page packets, exit states, segment-worker diagnoses,
rendered pages, and superseded July 30-August 1 reconstruction copies remain on
local disk but are ignored. They are reproducible authoring machinery, not
additional claim authority.

### BGS Restart Frontier

The August 6 result is an implemented and rendered candidate only. Human
naturalness, pleasurable reading, independent-reader acceptance, and PI
acceptance remain pending. Because pagination changed from 515 to 522 pages,
the smallest engineering follow-up is a fresh instrumented candidate inventory
and complete successor paragraph reconciliation. That diagnostic may veto an
incomplete repair record, but it cannot establish readability. The next
substantive acceptance action is an independent reader and PI verdict on the
same successor, not another unbounded reconstruction family.

## Captured Maliar State

The active content-preserving candidate is:

- source: `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_content_preserving_linear_survey_2026_07_31.tex`;
- PDF: `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_content_preserving_linear_survey_2026_07_31.pdf`;
- recorded PDF SHA-256: `fd57af5ff9112bf5a36587003d6093acaa4c8b763135b0ef4fe6cfef8061465d`;
- reset memo: `docs/AIpostdoc/reset_memos/maliar_content_preserving_rewrite_reset_2026_07_31.md`.

The durable corpus keeps source captures, source/access ledgers, technical
reading notes, foundation-choice records, source/LaTeX/code alignment,
candidate TeX/PDF files, and review/result records. Search-response caches,
text extracts, frozen render copies, and page renders are ignored.

### Maliar Restart Frontier

Obtain a prepared human reader's page-anchored verdict on the 55-page PDF and
repair only identified interruption points. The failed short rewrite remains a
negative comparison, not a replacement. No solver implementation, training,
GPU execution, likelihood, HMC, posterior, global-accuracy claim, solver
superiority claim, or R1 completion follows from the literature work. Any
numerical Stage A still requires its separate human authority and
target-specific evidence contract.

## Repository Hygiene Policy

The `.gitignore` policy is scoped by artifact family rather than broad file
extensions. A PDF, JSON, JSONL, or log can be claim-supporting evidence in this
repository, so global patterns would hide future canonical outputs. The rule
for this snapshot is:

- track human-authored source, code, tests, plans, reset/result/review records,
  durable scholarly sources, canonical reader-facing candidates, and the
  compact evidence needed to reproduce or audit recorded claims;
- ignore build byproducts, page renders, extracted text, provider/search
  caches, superseded reconstruction copies, and intermediate audit packets;
- promote an ignored output into Git only when a later evidence contract names
  it as necessary support for a claim or promotion decision.

This classification preserves a clean Git inventory without pretending that
every locally generated file is durable evidence.

## Verification Before Handoff

Run from the repository root:

```bash
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/validate_scholarly_readability_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
git status --short --branch
git ls-files --others --exclude-standard
```

Expected post-commit state: `main` matches `origin/main`, `git status` is clean,
and `git ls-files --others --exclude-standard` prints nothing. Ignored local
files are intentionally absent from a clean clone.

The final pre-commit verification rebuilt both canonical candidates into fresh
`/tmp` output directories. The BGS build produced 522 pages and the Maliar
build produced 55 pages. Their regenerated PDF byte hashes differ from the
tracked PDFs because pdfTeX embeds build timestamps, but each regenerated PDF
has the same page count and extracted-text SHA-256 as its tracked counterpart.
Neither clean log contains an undefined citation/reference, duplicate-label
warning, or fatal TeX error. The BGS log reproduces two overfull display-box
warnings: the dependency chain on physical page 208 (printed page 191) and the
candidate-family array on physical page 233 (printed page 216). Both pages were
inspected at readable resolution; all content is visible and no clipping was
observed. These are retained typography warnings, not a human-readability pass.

## Nonclaims

This snapshot does not establish human readability, scholarly acceptance,
scientific correctness, exact full-model BGS replication, posterior
convergence, Maliar solver validity, benchmark superiority, product readiness,
publication readiness, or safe unsupervised autonomy. It establishes only a
versioned restart boundary with claim dependencies preserved and generated
workspaces excluded from Git.
