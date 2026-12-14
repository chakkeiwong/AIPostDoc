# BGS D240 Limited-B16 Committee Report After Scope Certificate Plan

Date: 2026-06-30

## Objective

Produce a refreshed reader-facing PDF from the human derivation monograph after
D237, D238, and D239. The report must add the independent pydsge/Dynare
synthetic-data or known-truth validation requirement as a committee-submission
blocker beside the five earlier blocker families, preserve the D238
nonclosure, and implement the D239 scope decision: the strongest defensible
near-term report is a restricted limited-B16 reconstruction and validation
draft, not a final BGS replication report.

## Entry Conditions

- D237 inserted the six-blocker checklist into the current human monograph.
- D238 classifies the synthetic/known-truth requirement as a substitute-evidence
  boundary, not a closed validation gate.
- D239 certifies that the current defensible submission target is
  limited-surface-only; full final BGS remains blocked by active-CBL/full-54
  model-design boundaries and downstream gates.
- The current large monograph is
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex`.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong target | PASS: D240 targets a restricted limited-B16 committee draft. It does not target final BGS truth. |
| proxy metric | PASS: page count, PDF existence, and blocker prose are necessary but not scientific closure. |
| stale context | PASS: D238 and D239 are later than the D176/D237 report patch and must be folded into the rendered report. |
| hidden assumption | PASS: D240 assumes no new runtime evidence is available; it must not close blockers by wording. |
| artifact mismatch | PASS: the artifact must be a PDF monograph/report, not a short governance note. |
| missing stop condition | PASS: stop if the PDF fails to compile, rendered text lacks the six blockers, or text implies final-BGS readiness. |

Audit verdict: proceed. The report can be improved and rebuilt, but scientific
blockers must remain open unless the evidence in D238/D239 says otherwise.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the current monograph clearly state the six committee-submission blockers, including independent pydsge/Dynare synthetic/known-truth validation, and frame the current target as a limited-B16 draft rather than final BGS? |
| baseline | D176/D237 monograph plus D238 synthetic certificate and D239 scope certificate. |
| primary criterion | PDF compiles; rendered text contains a consistent six-blocker order; D238 and D239 boundaries are visible in prose; no final-BGS readiness claim appears. |
| veto diagnostics | missing sixth blocker; inconsistent blocker ordering; claim that limited B16 is final BGS; claim that synthetic validation is publication-grade; claim that flagged official-mask paths are structurally validated. |
| explanatory diagnostics | PDF page count, key rendered-text phrase checks, source diff against D176. |
| nonclaims | D240 does not close active-CBL/full-54, exact OBC, effect-size, regeneration, posterior-on-final-BGS, or synthetic known-truth blockers. It does not accuse the paper of being wrong. |
| preserving artifact | `docs/AIpostdoc/thesis_snapshots/bgs_d240_limited_b16_committee_report_after_scope_certificate_2026_06_30/` |

## Planned Actions

1. Copy the current monograph source into the D240 package.
2. Patch the D240 source, not the D176 source, to:
   - make the six blocker order consistent;
   - insert a concise D238/D239 scope certificate in reader-facing prose;
   - title/date the artifact as the D240 limited-B16 committee draft.
3. Compile with `latexmk -pdf`.
4. Extract text and check for required and forbidden phrases.
5. Write a phase result, senior-PI readout, and master-program update.

## Closure Rule

D240 closes as one of:

- `D240_LIMITED_B16_COMMITTEE_DRAFT_PDF_BUILT_BLOCKERS_OPEN`;
- `D240_REPORT_BUILD_BLOCKED`;
- `D240_OVERCLAIM_VETO_FAILED`.
