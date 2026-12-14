# Phase 5ZC Source Search Log

Date: 2026-07-13

Scope: bounded public scholarly retrieval and static inspection for one
post-freeze `BR` development task. Retrieved code was inspected but not
executed. No credential, private or paywalled retrieval, package installation,
GPU, paid model, broad clone, or publication action was used.

## Pre-Search Binding

The interface was frozen before source selection in `interface_freeze.json`.
The accepted pre-source validation is preserved in
`interface_freeze_validation.json`; it records freeze SHA-256
`51fcc15d2d0a4b07a3199d74bf21385c58c80c43380a8ee697a790909067b8d8`
and no task or source paths present at validation.

## Candidate Screen

| Candidate | Public record | Material scientific branches | Two-action fit | Decision |
| --- | --- | --- | --- | --- |
| ReScience issue 47, assortative matching and search | https://github.com/ReScience/submissions/issues/47 | documented NTU Figure 1 mismatch at `delta=0.1`; qualitative match at `delta=1.1` explicitly labeled speculative; Figure 2 instead supports `delta=0.1`; lost original Smith 2006 code; convergence caveats | yes, if the task preserves several explanations in one branch-state transition and then writes a bounded packet | selected |
| ReScience issue 66, plankton oscillations and chaos | https://github.com/ReScience/submissions/issues/66 | reproduction/runtime defects, robustness to growth-rate perturbations, parameter realism, ecological interpretation, plotting dependencies | no; the scientific robustness and environment branches cannot be fairly compressed into the frozen two-action budget | rejected for this diagnostic, not rejected scientifically |
| ReScience issue 74, discriminative Kalman filter | https://github.com/ReScience/submissions/issues/74 | platform incompatibility, dependency-driven numerical instability, stochastic neural training, cross-runtime table discrepancies, tuning sensitivity | no; environment repair and stochastic replication require a larger evidence and action budget | rejected for this diagnostic, not rejected scientifically |

The comparison used exact issue and comment captures under
`sources/rejected_candidates/`. Selection was based on fit to the already frozen
two-action diagnostic, so any pass is conditional on this source/task-fit
screen and cannot be interpreted as general transfer.

## Selected Source Retrieval

The selected repository is
`fgeoffroy/-Re-Assortative-matching-and-search`, pinned to public commit
`1e7c39b3b5c9fea893c7fda0411dd6133f263642`. The durable capture contains:

- the ReScience article PDF, LaTeX source, and bibliography;
- the repository README and the three small Python files that state the
  parameter choices and equilibrium routines;
- the ReScience submission issue and full public comment record;
- repository, tree, and commit metadata.

The public MIT DSpace item `1721.1/63295` exposed an `ORIGINAL` bitstream for
the 1997 Shimer-Smith working paper. That 3,159,625-byte PDF was durably
captured and technically inspected. It supports direct claims about the TU
model and its equilibrium equations in that working-paper version. It does not
substitute for Smith 2006 or prove equivalence to the final 2000 journal text.

## Primary-Text Access Attempts

| Target | Attempt | Observed state | Consequence |
| --- | --- | --- | --- |
| Shimer and Smith 2000, DOI `10.1111/1468-0262.00112` | OpenAlex, Crossref, Semantic Scholar, RePEc, MIT DSpace | journal version indexed closed; MIT supplied a public 1997 working-paper bitstream | use the working paper only with explicit version label; do not claim final-version identity |
| Smith 2006, DOI `10.1086/510440` | OpenAlex, Crossref, Semantic Scholar | journal version indexed closed; no repository PDF exposed | no direct primary-text claim about its captions, figures, or algorithm |
| Smith 1997, DOI `10.2139/ssrn.34242` | OpenAlex, Crossref, SSRN | metadata record found; SSRN request returned HTTP 403 and no PDF URL was exposed | record metadata and access blocker; do not infer caption equality except as reported by the ReScience article |

The searches do not establish that no other public or private copy exists.
They establish only the observed access state of these bounded attempts.

## Search Stop

The search stopped after three materially distinct candidates and successful
capture of one primary working paper plus the complete selected reproduction
record. Further source hunting would not change the narrow controller question
enough to justify delaying the predeclared diagnostic.

## Non-Claims

- universal source novelty is not established;
- Smith 2006 was not technically inspected from primary full text;
- original author intent is not established;
- the retrieved code was not executed;
- reviewer acceptance is a witness, not scientific truth;
- no reproduction, convergence, parameter-typo, model-validity, or transfer
  conclusion follows from this search.
