# BGS D137 Refreshed Final Strong-Tau Report Plan

Date: 2026-06-28

## Objective

Refresh the senior-PI-readable final BGS report after D136. D134/D135 already
validated a B16-with-limits PDF and limited code/doc gate. D136 materially
strengthened the runtime evidence by upgrading B16 to a stronger
posterior-diagnostic candidate with limits. D137 updates the report/PDF and
validation package so the reader-facing artifact matches the best current
evidence.

The endpoint is one of:

```text
D137_REFRESHED_FINAL_STRONG_TAU_REPORT_VALIDATED_WITH_LIMITS
D137_REPORT_REFRESH_BLOCKED_WITH_EXACT_REASON
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the final readable BGS report be refreshed so it accurately reflects D136 strong-tau evidence without overclaiming? |
| baseline/comparator | D134 PDF/report and D135 limited code/doc gate |
| primary criterion | A compiled PDF and Markdown/TeX sources that name D136 as the lead B16 evidence, validate all referenced artifacts, include D125/D127 fallback, and preserve all required nonclaims |
| veto diagnostics | missing D136 result/backend artifacts, missing PDF, missing nonclaims, overclaiming posterior convergence/moments/shock/counterfactual/QE headline/full-BGS truth, unreadable filesystem dump in the body, or source YAML/data/model edits |
| explanatory diagnostics | artifact validation TSV/JSON, PDF text extraction, overfull hbox count |
| not concluded | active `lamb_cbl` repair, full Section 5/full-54 BGS truth, publication-grade posterior convergence, posterior moments/economic interpretation, shock extraction, counterfactual readiness, QE/CBL headline replication, unique BGS truth |
| artifact | D137 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d137_refreshed_final_strong_tau_report_2026_06_28/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: refreshes D134/D135, not an unrelated report or older restricted endpoint. |
| proxy metric drift | PASS: D136 strong tau is described as stronger posterior-diagnostic evidence with limits, not publication-grade convergence or economic interpretation. |
| missing stop conditions | PASS: block on missing artifacts, missing PDF/text, missing nonclaims, or overclaim language. |
| unfair comparison | PASS: D125/D127 remains fallback and D136 is lead only for its declared claim class. |
| hidden assumptions | PASS: report states append-only continuations are not new independent chains. |
| stale context | PASS: D132-D136 artifacts are required inputs. |
| artifact irrelevance | PASS: D137 must produce reader-facing PDF and validation, not just artifact counts. |

Audit verdict:

```text
D137_PLAN_AUDIT_PASS_READER_FACING_REFRESH_AFTER_D136
```

## Work Order

1. Write a package-local report generator that reads D136/D135/D134/D132/D125.
2. Generate Markdown and TeX report sources with concise senior-PI tables.
3. Compile the PDF with `latexmk -pdf`.
4. Extract PDF text if `pdftotext` is available.
5. Validate all required artifacts and nonclaims into JSON/TSV.
6. Write D137 close record and update the master program with the verdict.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- New sampler/MCMC runtime.
- Shock extraction or counterfactual runtime.
- Active-CBL/full-BGS/posterior-moment/QE headline claims.
- Treating D137 as overall completion beyond the refreshed strong-tau-with-limits endpoint.
