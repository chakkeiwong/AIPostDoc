# BGS D288 Full-Draw Figure 4--5 Sampler Evidence Plan

Date: 2026-07-01

## Objective

Close or sharply narrow the remaining main-paper Figure 4--5 draw-count gap by
rerunning the author-style impulse-response diagnostics from the captured
author sampler at the draw counts stated in the published RES main paper:

- Figure 4: 2,000 prior draws and 2,000 posterior draws.
- Figure 5: 2,000 posterior draws.

Endpoint:

```text
D288_FULL_DRAW_FIGURE45_SAMPLER_EVIDENCE_PASS
D288_FULL_DRAW_FIGURE45_PARTIAL_WITH_PRECISE_BLOCKER
D288_FULL_DRAW_FIGURE45_RUNTIME_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the captured author sampler and author IRF formulas produce Figure 4--5 diagnostics at the published draw counts? |
| baseline/comparator | D270 bounded sampler-backed Figure 4--5 diagnostics; official RES main-paper Figure 4--5 captions; author `irfs1.py` and `irfs2.py`. |
| primary criterion | Package-local Figure 4 and Figure 5 PDF/PNG/NPZ artifacts exist using the target draw counts, with source anchors, sampler hash, runtime, and nonclaims. |
| veto diagnostics | model load failure, sampler unreadability, nonfinite IRF arrays, runtime failure before target draw counts, or accidental claim of pixel identity/independent structural validation. |
| explanatory diagnostics | draw counts, sampler shape/hash, runtime seconds by figure, array shapes, min/max finite summaries, rendered PDF-to-PNG checks. |
| not concluded | No exact pixel/coordinate match, no independent Dynare IRF validation, no exact OBC validation, no full BGS truth, no publication-grade posterior convergence. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d288_full_draw_figure45_sampler_evidence_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the target is the official RES Figure 4--5 captions and author IRF scripts, not local restricted-candidate IRFs. |
| stale sampler status | PASS: D270 captured and hashed `bgs_final0_sampler.h5`; D288 uses that captured file, not the old D267 no-sampler state. |
| proxy promotion | PASS: full draw counts improve figure evidence only; they do not certify OBC, final surface, or appendix I--L. |
| hidden draw-count mismatch | PASS: official text says Figure 4 uses 2,000 prior/posterior draws and Figure 5 uses 2,000 posterior draws; D288 uses these defaults. |
| runtime waste | PASS: the script can run a small smoke first and writes precise blockers/checkpoint artifacts for partial failures. |
| artifact irrelevance | PASS: D288 writes arrays, figures, status TSV, result JSON, and manifest; the result directly answers the Figure 4--5 draw-count gap. |

Audit verdict:

```text
D288_PLAN_AUDIT_PASS_FULL_DRAW_FIGURE45_EVIDENCE
```

## Work Order

1. Build a package-local runner that reuses the D270 historical pydsge loading
   compatibility and writes only to D288.
2. Run a small smoke if needed.
3. Run full target draw counts.
4. Inspect result JSON/TSV and generated arrays.
5. If full draw-count artifacts pass, update the final blocker ledger and
   monograph language from "bounded draw-count gap" to "full draw-count
   author-style sampler evidence; coordinate/pixel identity still open."

## Forbidden

- Source YAML/data/model/package edits.
- New MCMC/posterior sampling.
- Treating author-sampler IRFs as independent Dynare validation.
- Treating generated figures as pixel-identical RES figures without coordinate
  or rendered-PDF comparison.
- Final BGS truth or paper-error claims.
