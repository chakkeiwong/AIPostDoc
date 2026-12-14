# BGS D264 Official RES PDF Source-Integrity And Runtime Report Patch Plan

Date: 2026-06-30

## Objective

Patch the 229-page D176 human derivation monograph so it visibly records:

- the runtime timing statistics already present in the diagnostic evidence;
- that the source-critical Appendix C claims have been rechecked against the
  two official published RES PDF files supplied by the PI;
- that paper-error language remains conservative unless the published appendix
  itself supports the claim.

Target report:

`docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex`

Official source PDFs:

- `docs/A Structural Investigation of Quantitative Easing RES Boehl(24).pdf`
- `docs/A Structural Investigation of Quantitative Easing RES Appendix Boehl(24).pdf`

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong source baseline | PASS: user supplied the two official published RES PDFs; use these as the hard source witness for Appendix C and main-paper source claims. |
| accusing authors from stale working paper or YAML only | PASS: report patch must distinguish printed official appendix evidence from code/YAML witness evidence; no paper-error claim may rest only on YAML mismatch. |
| runtime timings overinterpreted as speed benchmark | PASS: include timings as diagnostic timing evidence, explicitly not an apples-to-apples pydsge-vs-Dynare benchmark. |
| appendix derivation audit too broad for a short patch | PASS: audit the source-critical anchors already used by D176: C.52--C.68, C.69--C.77, C.75 sign/timing, C.77 bank-held entrant asset base, official-mask/OBC boundaries. |
| PDF not refreshed | PASS: rebuild D176 PDF and extract text snippets after patch. |

Audit verdict: execute the scoped source-integrity and runtime patch.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D176 committee monograph now make its runtime evidence and official-published-source basis clear enough to avoid unfair claims against BGS? |
| baseline | Existing D176 report compiled on 2026-06-30, 229 pages, with D246/D258/D261 evidence but without a compact runtime timing section or explicit official RES PDF source-integrity certificate. |
| primary criterion | D176 TeX body patched and PDF rebuilt; text includes official PDF hashes/pages, conservative appendix-source audit language, and timing statistics for D213, D139A, D199, D257, D258, D261, D225, and D140. |
| veto diagnostics | Any new claim that the published paper is wrong without an official appendix anchor; any statement that pydsge is PyTorch/TensorFlow; any headline pydsge-vs-Dynare speed claim from non-comparable timings; PDF compile failure. |
| explanatory diagnostics | Extracted official PDF text anchors, source hash record, report text snippets, page count. |
| nonclaims | no final-BGS truth, no publication-grade posterior convergence, no exact-OBC validation of official masks, no independent proof that published counterfactuals are wrong, no formal runtime benchmark suite. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d264_official_res_pdf_source_integrity_and_runtime_report_patch_2026_06_30/` |

## Required Work

1. Extract/hash the two official RES PDFs and record page counts.
2. Search the official appendix extract for the Appendix C anchors used in D176.
3. Patch D176 with reader-facing runtime timing and official-source integrity
   paragraphs.
4. Rebuild the D176 PDF and extract text for spot checks.
5. Write a D264 close record with what was checked and what remains nonclaimed.

## Closure Rule

D264 closes as one of:

- `D264_OFFICIAL_SOURCE_AND_RUNTIME_PATCH_COMPILED`;
- `D264_BLOCKED_BY_OFFICIAL_PDF_EXTRACTION_FAILURE`;
- `D264_BLOCKED_BY_REPORT_COMPILE_FAILURE`;
- `D264_BLOCKED_BY_SOURCE_INTEGRITY_VETO`.
