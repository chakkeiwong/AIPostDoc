# BGS D270 Final Scientific Replication 8-Hour Goal Plan

Date: 2026-07-01

## Objective

Pursue the final scientific BGS replication target for up to eight hours. This
is stronger than the D269 committee-report content gate. The target is a final
scientific replication candidate only if the hard gates below pass; otherwise
the required output is a precise resolved-or-blocked report that names the
remaining scientific blockers and the smallest source-backed next actions.

## Final Scientific Replication Gates

1. Exact sampler-backed Tables 1--2 and baseline posterior/convergence route:
   capture the author-listed `bgs_final0_sampler.h5`, hash it, inspect the HDF
   structure, and attempt the exact author `mcmc_summary()` path or a faithful
   equivalent. If the sampler cannot be used, record the concrete blocker.
2. Exact OBC validation or accepted approximation standard for the official
   policy masks: build or identify an exact comparator, quantitative
   approximation bound, or source-backed corrected object. If not feasible,
   record why the current OBC boundary remains a true scientific blocker.
3. Final full-BGS candidate surface: resolve the five-object active-CBL
   contract or record why the restricted D246 paper-shadow surface cannot be
   promoted to final full-BGS.
4. Matched pydsge/Dynare code for the selected surface: runnable,
   package-local code for the same declared model surface, with parameter,
   observable, data, and likelihood mapping.
5. Key main and appendix replication evidence: main-paper graphs/tables plus
   appendix objects necessary for the paper's scientific claims, especially
   Table D.1, Figures E--H and N, and robustness appendices when they affect
   the verdict.
6. Final scientific report/doc update: human-readable final verdict with
   exact claims and nonclaims.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | Use D269 as the report-content baseline, but do not treat it as final scientific replication. The official RES main/appendix PDFs and author code/output remain the scientific baseline. |
| proxy metric | Page count, embedded figures, and sidecar counts cannot certify final replication. Promotion requires exact sampler/table, OBC, final-surface, matched-code, and key-result evidence. |
| missing stop condition | Stop only when all final scientific gates pass, the 8-hour budget frontier is reached, or every remaining lane is a true permission/scientific boundary. |
| stale context | D268/D269 corrected the sampler status: public 445,401,808-byte file reachable, not locally captured. D270 must try this route first under authorization. |
| hidden assumption | Restricted D246 is a committee surface, not a final full-BGS surface. Any final promotion needs the five-object active-CBL decision and rerun gates. |
| meaningless artifact risk | A new report chapter without a new scientific gate closure is not progress. Runtime/evidence must target the hard gates above. |
| overclaim risk | If exact sampler-backed tables pass, that still does not validate OBC or final full-BGS. If OBC remains blocked, final scientific replication remains blocked. |
| environment mismatch | Author pydsge objects likely require the historical Python 3.8 environment and compatibility shims from D140/D266. Record environment and failures exactly. |

Audit verdict: proceed. The first unavoidable hard gate is exact sampler-backed
Tables 1--2 and posterior/convergence access because the current report only
has a stored-draw comparison.

## Evidence Contract

Scientific question:

Can the BGS final scientific replication be completed from the official
published paper/appendix, author code, captured public outputs, and
package-local pydsge/Dynare reconstruction?

Baseline/comparator:

- official RES main paper and appendix;
- author code witnesses in D140;
- author public outputs `bgs_final0_meta.npz`, `bgs_final0_res.npz`, and
  author-listed `bgs_final0_sampler.h5`;
- D246 restricted pydsge/Dynare surface and D269 committee report.

Primary promotion criteria:

- exact sampler-backed table route passes or is replaced by a faithful
  equivalent with source/code justification;
- exact OBC validation or accepted approximation bound passes;
- final full-BGS surface is selected and has matched pydsge/Dynare code;
- key main and appendix objects are regenerated or precisely blocked;
- report is updated with a final scientific verdict.

Veto diagnostics:

- missing or unreadable sampler file for exact table route;
- author `mcmc_summary()` cannot run and no faithful equivalent is justified;
- OBC official masks remain no-exact-candidate with no approximation bound;
- final active-CBL surface remains unselected;
- pydsge and Dynare are not on the same declared surface;
- appendix objects needed for claims remain unregenerated;
- any final truth claim is made while a veto remains active.

Explanatory diagnostics:

- HDF group/dataset inventory;
- stored-draw versus sampler-summary differences;
- OBC flag/event tables;
- candidate-surface node cards;
- pydsge/Dynare likelihood residuals;
- appendix object triage updates.

Nonclaims:

- a passed table route alone does not prove the paper's structural claims;
- a restricted D246 bridge alone does not recover final full-BGS;
- author code is evidence, not an oracle;
- no accusation that the paper is wrong unless exact contradictory evidence
  passes the relevant gates.

## Execution Order

1. Create D270 package-local evidence directory and run manifest.
2. Capture the public sampler file into the D270 package-local output
   directory, with hash and size evidence.
3. Inspect sampler HDF structure and author `mcmc_summary()` requirements.
4. Attempt exact Tables 1--2 author summary or faithful equivalent.
5. If the table route passes, update the main report and move to the OBC
   validation gate. If it blocks, write the exact blocker and continue to the
   next independent lane that can still advance final replication.
6. Reassess OBC exact comparator/approximation evidence and pursue the
   smallest source-backed comparator or bound still available.
7. Reassess active-CBL/final-surface candidates only after table/OBC evidence
   is updated or blocked.
8. Update final report/readout and rerun a final scientific gate checker.

## Continuation After Exact Sampler Gate

The sampler gate has now passed for main-paper Tables 1--2. The next
progress-bearing lane is the appendix posterior/convergence lane:

1. Compare Appendix Table D.1 against the exact `mcmc_summary()` output using
   printed RES appendix values as the comparator.
2. Regenerate a sampler-backed Appendix N trace/convergence dossier from the
   captured HDF backend.
3. Record any discrepancy between the published Appendix N sampling description
   and the captured HDF structure before making traceplot claims.
4. Patch the monograph only with reader-facing scientific claims: exact D.1
   table status, convergence-dossier status, HDF structure, and nonclaims.

Continuation audit: this lane does not solve OBC exactness, final full-BGS
surface selection, active-CBL design, or pydsge/Dynare final-code matching. It
is nevertheless valid scientific progress because it closes or narrows a
published appendix replication object unlocked by the exact sampler capture.

## Allowed

- package-local public sampler download and hash capture;
- package-local copies/variants/scripts;
- bounded pydsge/Dynare diagnostics;
- HDF/NPZ inspection;
- source/code inspection;
- Claude read-only review if useful and bounded;
- report/code/evidence updates.

## Forbidden

- source YAML/data/model edits;
- upstream pydsge edits;
- branch deletion;
- unbounded posterior/MCMC;
- final BGS truth claims unless all final scientific gates pass;
- treating D269 committee-report readiness as final scientific replication.
