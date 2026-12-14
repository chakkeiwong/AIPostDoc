# BGS D427 Final Submission Document Closure Plan

Date: 2026-07-05 HKT

## Objective

Turn the current BGS monograph into a committee-submission-ready final report:
reader-first, self-contained, scientifically honest, and explicit about what is
proved, conjectured, repaired, or still blocked. D427 is the durable objective
block that sits above the current phase-local report lanes. It is not a single
chapter patch. It is the end-to-end document closure pass.

## Skeptical Plan Audit

Wrong-baseline risk: high. The baseline is the current report plus D426, not a
fresh rewrite from scratch.

Proxy-metric risk: high. Page count, PDF success, or extra artifacts are not
success by themselves.

Hidden-assumption risk: high. The report already contains many technical
results, but several sections still read like a research notebook instead of a
committee document.

Audit verdict: proceed with chapter-level repair, readability repair, and
evidence-led integration. Do not stop after a subchapter or PDF rebuild if a
safe next frontier remains.

## Evidence Contract

Question: Can the existing monograph be repaired into a final submission
document that a committee can read without the original paper open?

Baseline/comparator: the current PDF/TeX, D426 candidate-led appendix plan,
D424 documentation closeout lane, D425 closeout gap summary, and the current
source/code evidence corpus.

Primary pass criterion: the final document has a self-contained introduction,
systematic foundation chapters, readable appendix routes, implementation
chapters, replication/evidence chapters, and a final verdict chapter with
explicit nonclaims.

Veto diagnostics:

- any cryptic shorthand that only Codex can parse;
- any equation or figure reference that is not restated in plain language;
- any appendix route stated as fact when it is only a hypothesis or candidate;
- any claim of exact OBC, publication-grade posterior convergence, or final
  BGS truth without evidence;
- any missing final-gap statement;
- any chapter that still requires the source paper open for basic reading.

Explanatory diagnostics: chapter delta table, appendix route ledger, evidence
status table, readability review notes, and a final committee-facing verdict.

Artifact preservation: updated TeX, rebuilt PDF, extracted text, review notes,
and a close record for the document-closure block.

## Execution Steps

1. Audit the current chapter spine and write a chapter-delta table that names
   what must be rewritten, expanded, or left as-is.
2. Rewrite the introduction and roadmap so the reader understands the goal,
   the predecessor ladder, the candidate-building logic, and the nonclaims
   before entering the technical chapters.
3. Deepen the foundation chapters so they read like a self-contained derivation
   sequence:
   - GK2013 study-copy and notation contract;
   - SW backbone and its BGS role;
   - OccBin before efficient OBC;
   - efficient OBC representation;
   - applied ZLB/BGS bridge.
4. Rewrite the BGS delta and Appendix I-L material as explicit candidate
   routes with source claim, delta, hypothesis node, evidence status,
   remaining blocker, and next legitimate frontier.
5. Rewrite the pydsge-bug and Dynare-implementation chapters so a fresh
   student can reproduce the local reconstruction path, understand the bugs,
   and see how the code connects back to the mathematics.
6. Rewrite the numerical evidence / MCMC / replication chapter so the reader
   can see what was compared, what matched, what did not, what is only a
   bounded check, and what remains non-claim.
7. Add or repair the final synthesis chapter so the report ends with a clear
   verdict, a blocker summary, and explicit committee-facing nonclaims.
8. Rebuild the PDF, extract fresh text, and run common-sense reads as:
   - a first-year PhD student;
   - a skeptical committee member;
   - a modeler who only has the PDF.
9. Patch the same document if any reader-facing confusion, unsupported claim,
   or missing explanation remains.
10. Repeat the review-and-repair loop up to 5 rounds for the same blocker
    class, then either converge or write a true blocker result.

## Stop Conditions

D427 may stop only when:

- the final submission document has a self-contained introduction and reader
  roadmap;
- the technical chapters are systematic rather than note-like;
- Appendix I-L are readable candidate routes with explicit evidence status;
- the pydsge and Dynare chapters explain the code path and the bug path;
- the replication/evidence chapter states the results and limits plainly;
- the final verdict chapter is explicit about nonclaims and remaining gaps;
- the PDF rebuild succeeds and the rendered text confirms the committee-facing
  wording.

D427 is not a valid project stop if a safe next frontier still exists inside
the same document-closure objective. In that case, draft the next subplan and
continue.
