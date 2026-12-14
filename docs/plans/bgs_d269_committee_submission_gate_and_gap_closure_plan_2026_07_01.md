# BGS D269 Committee-Submission Gate And Gap-Closure Plan

Date: 2026-07-01

## Objective

Continue from D268 until the BGS committee-submission report is either
committee-submission ready or blocked by a true PI permission/scientific
boundary. The agent must not stop merely because a phase result exists. Before
any stop, rerun the committee-submission checklist below. If any safe gap
remains, continue to the next gap.

## Required Committee-Submission Conditions

The report must include, in reader-facing form:

1. embedded main-paper replication figures;
2. main table comparison and exact-sampler/no-sampler/access certificate;
3. Figures 4--5 status;
4. appendix triage;
5. OBC boundary;
6. final candidate-surface statement;
7. clear final verdict with nonclaims.

These are necessary but not sufficient. A committee-submission-ready verdict
also requires no unresolved blocker whose closure is feasible without crossing
a real permission/scientific boundary.

## Current D268 Baseline

D268 produced a 255-page D176 monograph with embedded official-versus-generated
main-paper Figure 1--5 comparison sheets. It corrected the sampler blocker,
created appendix triage, recorded final-surface and matched-implementation
evidence, and stated the OBC boundary.

The D268 phase result explicitly says the overall BGS project remains open.
D269 therefore begins from a report that has many required ingredients, but
still needs a committee gate that says which conditions are present, which are
only partial, and which remaining blockers require authorization or deeper
scientific work.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | Use the rebuilt D176/D268 PDF and the official RES main/appendix PDFs as the baseline, not older limited-B16-only reports. |
| proxy metric | Presence of figures, page count, and sidecar files cannot certify committee readiness. The gate must inspect report text and claim status. |
| missing stop condition | Stop only if the final checklist passes, or if every remaining gap is a true PI permission/scientific boundary. |
| stale context | D268 corrected the sampler status from local absence to public large-file pending authorization. Do not revert to no-public-sampler language. |
| hidden assumption | A restricted D246 submission is different from a final full-BGS submission. The gate must keep that distinction visible. |
| meaningless artifact risk | A checklist sidecar alone is not progress. The monograph must gain reader-facing checklist/verdict text and be rebuilt. |

Audit verdict: proceed. The first safe gap is a committee-submission gate
matrix plus a reader-facing report patch that makes the current acceptance
state explicit.

## Evidence Contract

Question:

Does the current D176/D268 report meet the named committee-submission
conditions, and if not, what exact gaps remain?

Baseline/comparator:

- D176/D268 TeX/PDF/text extract;
- D268 phase result and evidence packets;
- official RES main paper and appendix.

Primary criterion:

- Produce a gate matrix with condition, report evidence, status
  (`PASS`, `PARTIAL`, `BLOCKED_PERMISSION`, `BLOCKED_SCIENTIFIC`, or `FAIL`),
  next action, and stop implication.
- Patch the monograph with a reader-facing committee-submission gate section.
- Rebuild PDF and refresh extracted text.

Veto diagnostics:

- Calling the report committee-ready while exact sampler-backed table reruns,
  appendix replication, final full-BGS surface, or OBC/effect-size validation
  are still open.
- Treating the required seven conditions as sufficient for final scientific
  validity.
- Hiding nonclaims in sidecars only.

Nonclaims:

- no final full-BGS code;
- no exact sampler-backed posterior-table rerun unless the large file is
  authorized, downloaded, hashed, inspected, and run;
- no exact structural OBC validation;
- no proof the paper is wrong.

## Stop Rule

Before stopping:

1. rerun the D269 gate matrix;
2. inspect whether any `FAIL` or safe `PARTIAL` row remains;
3. if a safe row remains, continue to that row;
4. if only `BLOCKED_PERMISSION` or `BLOCKED_SCIENTIFIC` rows remain, write the
   exact blocker and requested authorization or scientific decision;
5. do not mark the overall goal complete unless the final report/code gates
   actually pass.

## Initial Execution

1. Build a gate-check script over the D176/D268 PDF text and D268 package.
2. Produce `run/d269_committee_submission_gate.tsv`.
3. Patch the monograph with a reader-facing committee-submission gate section.
4. Rebuild the PDF and refresh text extract.
5. Rerun the gate. If safe gaps remain, continue.
