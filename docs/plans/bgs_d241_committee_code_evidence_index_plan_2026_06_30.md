# BGS D241 Committee Code Evidence Index Plan

Date: 2026-06-30

## Objective

Create a committee-facing code evidence index for the D240 limited-B16 report.
The index must let a fresh reader connect the report's computational claims to
exact preserved files: pydsge surface inputs, Dynare replay files, likelihood
accounting, author-output replay, official-mask/OBC diagnostics, regeneration
diagnostics, and synthetic/known-truth boundary evidence.

D241 must not run new blind diagnostics or claim that code evidence closes the
six committee blockers.

## Entry Conditions

- D240 produced a 228-page limited-B16 committee draft.
- D234 provides a short limited-B16 reproducibility surface and file manifest.
- D141 provides an older final-code index, now demoted to evidence support.
- D238/D239 preserve the latest synthetic-boundary and submission-scope
  decisions.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong target | PASS: target is code-evidence traceability for D240, not final BGS validation. |
| proxy metric | PASS: file existence/hashes prove preservation only, not scientific closure. |
| hidden assumption | PASS: package-local files are working copies/evidence artifacts, not upstream source edits. |
| stale context | PASS: D241 must include D238/D239/D240, not stop at D141/D234. |
| artifact mismatch | PASS: output must be a reader-facing index and machine-checkable manifest/check script. |
| stop condition | PASS: stop if required referenced artifacts are missing or if the index implies final BGS readiness. |

Audit verdict: proceed.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a fresh committee reader locate the current code evidence and understand exactly what each artifact proves and does not prove? |
| baseline | D139A, D140, D153-D157, D199-D201/D236, D234, D238, D239, D240. |
| primary criterion | Produce a human-readable index, TSV manifest, and local validation script; all required artifact paths exist; nonclaims are explicit. |
| veto diagnostics | missing required code artifacts, stale D141-only index, final-BGS overclaim, treating selected-point parity as posterior or synthetic validation, treating flagged regeneration as structural validation. |
| explanatory diagnostics | file sizes, SHA256 hashes, claim-class table, fresh-student reproduction route. |
| nonclaims | no new runtime evidence, no final BGS code, no active-CBL/full-54 repair, no exact OBC validation, no publication-grade known-truth validation. |
| preserving artifact | `docs/AIpostdoc/thesis_snapshots/bgs_d241_committee_code_evidence_index_2026_06_30/` |

## Planned Actions

1. Inspect current code evidence records and D240 report checks.
2. Write a D241 index with claim classes, exact paths, evidence role, and
   nonclaims.
3. Write a TSV manifest with required artifacts and expected existence.
4. Write and run a small local validator over the TSV manifest and rendered
   D240 text.
5. Update the master program with D241 status.
6. Stage D240 and D241 evidence files plus plan updates for git tracking.

## Closure Rule

D241 closes as one of:

- `D241_COMMITTEE_CODE_EVIDENCE_INDEX_BUILT_BLOCKERS_OPEN`;
- `D241_CODE_EVIDENCE_INDEX_BLOCKED_MISSING_ARTIFACTS`;
- `D241_OVERCLAIM_VETO_FAILED`.
