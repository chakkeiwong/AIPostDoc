# BGS Foundation v2 Final Foundation Report

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

## Objective-Output Contract

Create a canonical foundation package that teaches a standard NK/ZLB/OBC baseline before BGS
QE/banking extensions. Do not claim thesis completion, BGS correctness, local executable runtime,
or Snapshot 07 readiness before foundation review.

## Selected Canonical Foundation

Selected primary foundation:

```text
PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB model,
        Section 5 plus companion model_dnk code pair.
```

Sims-Wu, Smets-Wouters, and BGS are extension/project sources, not a composite primary.

## Sources And Code Inspected

Canonical/external sources inspected:

- SRC-001 Guerrieri-Iacoviello OccBin paper;
- SRC-002 OccBin `model_dnk` code/docs;
- SRC-003 Sims-Wu QE/ZLB paper;
- SRC-004 Smets-Wouters medium-scale DSGE paper.

Project variation:

- SRC-005 BGS paper/YAML/local diagnostic witnesses.

Code/model sources:

- CODE-001 `dnk.mod`, cited_not_run;
- CODE-002 `dnk_zlb.mod` and `runsim_dnk.m`, cited_not_run;
- CODE-003 BGS YAML, project witness;
- CODE-004 local diagnostic `.mod`, not canonical.

No pydsge, Dynare, MCMC/HMC, posterior, or likelihood job was run.

## Foundation Chapters

Chapter source: `foundation_chapters.tex`

Chapter PDF: `foundation_chapters.pdf`

Build log: `foundation_build_log.md`

Displayed equations: 8

Displayed foundation equations:

- FEQ-NK-002 Euler condition;
- FEQ-NK-003 Phillips curve;
- FEQ-NK-004 notional Taylor rule;
- FEQ-NK-005 slack-regime equality;
- FEQ-NK-006 gross lower-bound rule;
- FEQ-NK-007 OccBin two-regime representation;
- FEQ-NK-008 source-level resource relation;
- FEQ-NK-009 production function.

Every displayed equation has visible source reference, metadata IDs, derivation row, and code
alignment row.

## Source-To-LaTeX-To-Code Alignment

Alignment artifact: `source_latex_code_alignment_matrix.md`

Verdict: 8/8 displayed equations have source-equation, notation, derivation, and code-block
linkage.

## Project Extension Map

Extension map: `project_extension_map.md`

Mapped BGS active claims:

- policy/ZLB;
- exogenous QE;
- endogenous QE;
- central-bank liquidity;
- habit/C.52;
- banking balance sheet/incentive constraint.

BGS habit/C.52 and banking derivations remain blocked gaps. They are not written as solved
foundation math.

## Quantitative Foundation Coverage Gate

Coverage gate: `foundation_coverage_gate.md`

Current label:

```text
canonical_foundation_alignment_pass_pending_claude_reviews_and_pdf_build
```

## NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` | 8/8 | `foundation_chapters.tex` | PASS |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference | 8/8 | source refs before equations | PASS |
| NC03 | every displayed equation exposes `foundation_equation_id` | 8/8 | metadata blocks | PASS |
| NC04 | every displayed equation exposes resolving `source_id` | 8/8 | metadata blocks | PASS |
| NC05 | every displayed equation resolves to `source_equation_id` | 8/8 | metadata blocks | PASS |
| NC06 | every nontrivial symbol resolves to `notation_id` | 8/8 | metadata blocks | PASS |
| NC07 | every displayed equation resolves to `derivation_obligation_id` | 8/8 | metadata blocks | PASS |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate | 8/8 | metadata and alignment matrix | PASS |
| NC09 | accepted substrate review artifacts and live Stage 3 authorization/review artifacts are present | yes | Stage 2 reviews, `claude_substrate_review.md`, `stage3_prose_authorization_gate.md`, local target-class reviews | PASS |
| NC10 | no generic textbook paraphrase without source grounding | yes | source-grounded chapter | PASS |

## Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted | 8 | report | PASS | `foundation_chapters.tex` |
| displayed equations with accepted substrate ID resolution | 8/8 | 100% | PASS | `source_latex_code_alignment_matrix.md` |
| displayed equations with source-and-derivation linkage | 8/8 | 100% | PASS | alignment matrix |
| displayed equations with visible source references | 8/8 | 100% | PASS | chapter source |
| displayed equations with code alignment or accepted certificate | 8/8 | 100% when relevant | PASS | CB-001-CB-008 |

## Gold-Standard Comparator Scoring

| dimension | comparator requirement | package evidence | pass_fail |
| --- | --- | --- | --- |
| citation density | adjacent source rows/equations | source refs before all displayed equations | PASS |
| derivation density | derivation ID/status for displayed equations | DER-002 through DER-009 complete | PASS |
| notation provenance visibility | notation IDs visible | metadata and alignment matrix | PASS |
| source-equation traceability | trace to inventory | A001-A008 | PASS |
| code correspondence | code block/certificate | CB-001-CB-008 plus no-run certificate | PASS |
| reader-facing motivation | teach baseline first | BGS appears only as later extension/gap | PASS |

## Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | no equation-level labels/visible source refs/IDs/derivation/code metadata under v3/v4 audit | fail | REJECT | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | no equation-level labels/visible source refs/IDs/derivation/code metadata; depends on failed foundation | fail | REJECT | REJECT |

## What This Foundation Does Not Certify

- BGS is not corrected.
- BGS banking is not derived.
- BGS habit-growth normalization is not resolved.
- Local baseline code was not run.
- Snapshot 07 is not written.
- Thesis completion is not claimed.

## Required Next Action

External Claude review round 01 rejected this package. Round 01 vetoes were recorded in
`round_01_claude_foundation_review.md`. The package has now been patched with:

- `stage3_prose_authorization_gate.md`;
- `scholarly_foundation_chapter_review.md`;
- `hostile_fresh_scholarly_review.md`;
- `fake_work_detection_review.md`;
- refreshed coverage-gate rows;
- improved PDF metadata wrapping.

Required next action:

```text
canonical_foundation_alignment_review
scholarly_foundation_chapter_review
hostile_fresh_scholarly_review
fake_work_detection_review
```

Stage 4 Snapshot rewriting remains blocked until the foundation package passes or honestly fails
with a precise blocker.
