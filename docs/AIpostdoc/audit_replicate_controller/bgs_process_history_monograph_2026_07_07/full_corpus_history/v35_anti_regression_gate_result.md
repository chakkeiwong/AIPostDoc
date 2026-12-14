# V35 Anti-Regression Gate Result

Date: 2026-07-09

Status: `PASS_WITH_LIMITS`

## Candidate

- TeX:
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v35.tex`
- PDF:
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v35.pdf`
- Text extract:
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v35_pdf_text.txt`

## Comparator

- V34 PDF pages: 107 in the previous phase record; current local V34 text
  extract has 30,552 words.
- V35 PDF pages after this pass: 131.
- V35 extracted words after this pass: 38,925.

## Required V35 Body Delta

The V35 body adds a design-remedy blueprint rather than only new governance
files. New or substantially repaired reader-facing chapters include:

- `The Product Architecture We Actually Need`
- `The Run Directory As The Memory Of The Junior PI`
- `Scheduler, Frontier Queue, And Stop-Time State Machine`
- `Validator Contracts And Regression Fixtures`
- `How The Existing CLI Skeleton Should Grow`
- `Implementation Tickets That Would Prevent The Repeat Failure`
- `A Worked Lifecycle: From Paper Intake To Valid Stop`

## Gate Checks

### Too-Small Regression

Verdict: `PASS`

V35 does not shrink the document to avoid difficult design material. It expands
the design/remedy body and preserves the longform process-history structure.

### Artifact-List Regression

Verdict: `PASS_WITH_LIMITS`

V35 uses concrete object names and command names, but the new section explains
their purpose in prose: product architecture, memory, scheduler behavior,
validator inputs, acceptance tests, and lifecycle. It is not only a path/table
wall. Remaining risk: long code/verdict identifiers create some typographic
roughness.

### Design-Slogan Regression

Verdict: `PASS`

V35 adds state objects, scheduler transitions, stop packet, frontier queue,
validator contracts, regression fixtures, and implementation tickets. The new
ticket chapter maps failures to concrete build items and expected verdicts.

### Product-Readiness Overclaim

Verdict: `PASS`

V35 explicitly states the current local `audit-replicate` skeleton is a
substrate, not a product. It preserves nonclaims for product readiness,
universal replication, fresh public retrieval, runtime execution, final BGS
truth, and committee acceptance.

### Objective Delta

Verdict: `PASS_WITH_LIMITS`

The main body changed materially relative to V34. The named gap was the
design/remedy section being too hand-wavy and not tied to concrete engineering
mechanisms. V35 narrows that gap by adding product architecture, data/state
contracts, scheduler behavior, fixture tests, and implementation tickets.

## Build Evidence

- `latexmk -pdf -interaction=nonstopmode bgs_replication_bumpy_ride_monograph_v35.tex`
  completed successfully.
- `pdftotext` completed successfully.
- `pdfinfo` reports 131 pages.

## Remaining Limits

- The PDF has LaTeX overfull/underfull warnings from long code identifiers and
  chapter headers. These are polish issues, not build blockers.
- The design chapter is still a monograph blueprint, not an implemented
  scheduler or product runtime.
- No fresh external retrieval, runtime, or pilot paper execution was performed.
