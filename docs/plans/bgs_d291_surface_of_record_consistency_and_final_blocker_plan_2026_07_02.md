# BGS D291 Surface-Of-Record Consistency And Final Blocker Plan

Date: 2026-07-02

## Objective

Repair the committee report's reader-facing surface language after the D283,
D285, D287, D289, and D290 evidence updates. The report must clearly separate:

1. the older D246 paper-shadow restricted candidate;
2. the current active-lambda paper-shadow surface-of-record;
3. the still-unmet final full-BGS replication standard.

D291 is a consistency and claim-boundary pass. It does not run new posterior,
OBC, Dynare, or pydsge diagnostics.

Endpoint:

```text
D291_SURFACE_OF_RECORD_CONSISTENCY_PATCH_ACCEPTED
D291_SURFACE_OF_RECORD_CONSISTENCY_BLOCKED_BY_CONFLICTING_EVIDENCE
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the current report state the live candidate surface consistently after D283/D285/D287/D289/D290? |
| baseline/comparator | Existing committee report text; D283 active-lambda surface-of-record result; D285 four-point pydsge/Dynare bridge; D287 post-D286 final scientific closure; D289 posterior/convergence dossier; D290 OBC boundary certificate. |
| primary criterion | Patch report prose so a committee reader sees active-lambda paper-shadow as the live restricted surface-of-record, D246 as predecessor/restricted baseline evidence, and final full-BGS as still blocked. |
| veto diagnostics | Any patch that claims final full-BGS recovery, global pydsge/Dynare identity, exact OBC validation, publication-grade posterior convergence, paper-error verdict, or Appendix I--L same-object replication. |
| explanatory diagnostics | Occurrences of stale `current D246` language; D283/D285/D287 status; D289 and D290 nonclaims; final blocker list. |
| not concluded | No new runtime result; no new model truth; no final scientific replication; no paper-error claim. |
| artifact | Updated TeX/PDF text plus a D291 result note under the active foundation corpus. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the plan uses D283/D287 as the surface-of-record authority and D285 as the bridge authority. |
| proxy promotion | PASS: a stronger selected-surface bridge is not treated as final full-BGS recovery. |
| stale context | PASS: D289 changed sampler/convergence status and D290 changed OBC boundary status; neither reverses the D283 surface selection. |
| hidden assumption | PASS: D291 assumes only that the report should be internally consistent with accepted project evidence, not that active-lambda is scientifically final. |
| command irrelevance | PASS: text grep, focused patch, PDF rebuild, and extracted-text verification directly answer the report-consistency question. |
| stop condition | PASS: stop after the report says active-lambda is the live restricted surface and final blockers remain, or block if evidence conflicts. |

Audit verdict:

```text
D291_PLAN_AUDIT_PASS_SURFACE_OF_RECORD_CONSISTENCY
```

## Work Order

1. Locate stale D246-as-current wording and surface-of-record language.
2. Patch only reader-facing prose needed to align the report with D283/D285/D287/D289/D290.
3. Write a concise D291 phase result and gap update.
4. Rebuild the PDF and refresh extracted text.
5. Verify the PDF text contains active-lambda surface-of-record language and does not introduce forbidden claims.

## Forbidden

- Source YAML/data/model edits.
- New posterior, Dynare, pydsge, OBC, or MCMC runtime.
- Final full-BGS, paper-error, exact-OBC, global-code-identity, or publication-grade convergence claims.
