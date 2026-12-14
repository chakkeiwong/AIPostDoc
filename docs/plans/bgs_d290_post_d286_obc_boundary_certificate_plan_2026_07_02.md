# BGS D290 Post-D286 OBC Boundary Certificate Plan

Date: 2026-07-02

## Objective

Close the current OBC decision frontier as far as the existing evidence allows.
D290 does not run a new extraction or counterfactual simulation. It asks
whether the current post-D286 evidence is enough to accept an exact-OBC or
approximation-standard gate, or whether the committee report must keep the OBC
blocker active with precise reopening conditions.

Endpoint:

```text
D290_POST_D286_OBC_BOUNDARY_CERTIFICATE_ACCEPTS_GATE
D290_POST_D286_OBC_BOUNDARY_CERTIFICATE_REJECTS_GATE
D290_POST_D286_OBC_BOUNDARY_CERTIFICATE_BLOCKED_BY_MISSING_EVIDENCE
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | After D263 and D286, can the official-mask counterfactuals be promoted to exact structural OBC evidence or accepted approximation evidence? |
| baseline/comparator | D263 committee OBC approximation nonacceptance certificate; D229 approximation-error-bound infeasibility packet; D217 accepted-approximation gate; D286 fresh active-lambda extraction OBC gate; current committee report. |
| primary criterion | Accept only if exact comparator evidence or accepted approximation-error-bound evidence exists after D286. Otherwise write a post-D286 nonacceptance certificate and report patch. |
| veto diagnostics | D286 official zero-exact events remain positive; official masked rows remain flagged; no quantitative approximation-error bound exists; no accepted timing-aware Dynare/OccBin comparator exists; report overclaims structural effect-size validation. |
| explanatory diagnostics | D263/D229/D217 prior evidence, D286 point count, extraction pass count, official row/event counts, strongest-horizon zero-exact events, maximum plotted-path delta, reopening conditions. |
| not concluded | No paper-error claim, no final BGS truth, no claim that the author-output counterfactuals are useless, no new runtime evidence. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D290 uses the latest fresh active-lambda OBC gate from D286, not only older B16/D263 evidence. |
| proxy promotion | PASS: finite paths, author-output replay, and mechanical quantities remain explanatory; they do not certify structural OBC effect sizes. |
| stale context | PASS: D286 removed the fresh-extraction caveat and still found OBC blocked; D289 changed posterior/convergence, not OBC. |
| hidden assumption | PASS: the certificate treats pydsge flags as veto evidence only in the absence of an exact comparator or approximation-error bound. It does not treat pydsge as an oracle about the paper. |
| command irrelevance | PASS: the script aggregates accepted evidence rows and writes a decision matrix; it directly answers the gate question. |
| stop condition | PASS: stop after certificate/report patch, or block only if D263/D286 evidence files are missing. |

Audit verdict:

```text
D290_PLAN_AUDIT_PASS_POST_D286_OBC_BOUNDARY_CERTIFICATE
```

## Work Order

1. Create a package-local D290 evidence directory.
2. Build a package-local aggregator that reads D263/D229/D217/D286 result
   artifacts and emits a decision matrix.
3. Write a post-D286 OBC boundary certificate, phase result, gap ledger, and
   senior-PI readout.
4. Patch the committee report's OBC boundary/final verdict sections with the
   D290 conclusion and reopening conditions.
5. Rebuild the PDF and refresh PDF text.

## Forbidden

- New extraction, new posterior sampling, or new counterfactual runtime.
- Source YAML/data/model edits.
- Paper-error claims.
- Treating D290 as final scientific BGS replication.
