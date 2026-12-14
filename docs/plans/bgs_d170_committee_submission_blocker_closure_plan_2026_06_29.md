# BGS D170 Committee-Submission Blocker Closure Plan

Date: 2026-06-29

## Objective

Execute a bounded committee-submission push against the six live scientific
blockers after D169:

1. full-path exact OBC comparator;
2. official effect-size validation;
3. final candidate model decision;
4. publication-grade posterior evidence;
5. independent regeneration pipeline;
6. independent synthetic-data or known-truth validation for both pydsge and
   Dynare.

D170 must either close gates with positive evidence, or write exact
committee-readable blockers and the next source-backed node. It must not call a
resolved-or-blocked phase report an overall BGS completion.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current package-local BGS evidence be advanced from a D169 blocked monograph to a committee-submission candidate by closing or exactly blocking the six scientific gates? |
| baseline/comparator | D169 blocker synthesis, D168 202-page monograph, D143 empirical gate matrix, D139A pydsge-Dynare same-surface bridge, D140 author-output replay, D153-D167 event-level OBC evidence. |
| primary pass criterion | All six gates have either accepted positive evidence satisfying their gate definitions, or exact blockers with source/code evidence, diagnostic artifact paths, and no hidden “we have not checked” gaps. |
| committee-ready criterion | Stricter than primary pass: all six gates are positive or committee-acceptable nonclaims, the human monograph is refreshed with these conclusions, and the PDF builds and reads as a human report. |
| veto diagnostics | A gate is marked closed by artifact count only; a mechanics scaffold is treated as synthetic known-truth validation; author-output replay is treated as independent regeneration; event-level OBC evidence is treated as full-path validation; diagnostic posterior chains are treated as publication-grade posterior evidence; report prose hides unresolved scientific blockers. |
| explanatory diagnostics | Artifact inventories, path checks, feasibility matrix, tiny bounded probes, source/code line references, and exact next-node worklists. |
| nonclaims | No published-paper-error claim; no final BGS truth; no source YAML/data/model edits; no unbounded posterior/MCMC; no committee-ready claim unless all gates pass. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d170_committee_submission_blocker_closure_2026_06_29/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: baseline is D169 six-blocker state after adding the synthetic known-truth blocker, not an older D138/D143 limited endpoint. |
| proxy metric treated as promotion | PASS WITH GUARD: D170 may use feasibility/probe diagnostics only to nominate or veto next steps unless the gate definition itself is satisfied. |
| missing stop conditions | PASS: stop only if all gates pass and PDF/report gate passes, or if every live path has an exact blocker/next node, or if runtime/tool permission prevents legitimate next diagnostics. |
| unfair comparison | PASS WITH GUARD: pydsge/Dynare comparisons must use the same candidate surface, data, observables, parameter transforms, likelihood accounting, and declared tolerances. |
| hidden assumptions | PASS WITH GUARD: default candidate is restricted B16 because D136/D139A/D143/D169 are built on it; any active-CBL/full-surface claim requires a separate branch. |
| stale context | PASS: D169 and D168 are treated as current; D143 is still the latest empirical gate matrix for synthetic known-truth status. |
| artifact would not answer question | PASS WITH GUARD: the first artifact is a gate feasibility inventory; it cannot certify committee readiness and must be followed by targeted diagnostics. |

Verdict:

```text
D170_PLAN_AUDIT_PASS_FOR_BLOCKER_CLOSURE_EXECUTION_WITH_STRICT_NONCLAIMS
```

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| restricted B16 as selected candidate surface | D132/D136/D138/D143/D169 | strongest current package-local candidate with pydsge-Dynare bridge | hides active-CBL/full-surface failures | candidate-surface row in feasibility matrix | baseline |
| D139A as Dynare bridge | D139A result package | closest existing Dynare representation of B16 | only one raw/mode point; not synthetic recovery | inspect Dynare replay files and mapping tables | baseline evidence |
| D140 as author-output replay only | D140 result package | confirms public stored outputs reproduce headlines | overclaimed as independent regeneration | regeneration gate distinguishes stored replay from fresh pipeline | reviewed default |
| D168 as current human report | D168 monograph package | latest reader-facing PDF | prose may lag new blockers | text scan for six blockers before committee claim | baseline |
| synthetic validation must be known-truth | D143/D169 and scientific policy | mechanics scaffolds are not correctness evidence | false confidence from synthetic mode file | search for accepted known-truth artifacts and design exact preflight | reviewed default |

## Execution Phases

### D170-A Gate Inventory And Feasibility Triage

Create a six-gate feasibility matrix from live artifacts. For each gate, record:
current status, strongest evidence, missing positive evidence, executable
entry points, likely smallest bounded diagnostic, and whether a committee-ready
claim is possible in this D170 window.

### D170-B Synthetic Known-Truth Preflight Design

Inspect pydsge and Dynare candidate files to decide whether a genuine bounded
known-truth synthetic test can be built package-locally. The design must name
the data-generating path, known object, implementation used for generation,
implementation(s) used for evaluation/recovery, tolerances, and vetoes.

This phase may run only a tiny smoke/probe if the design is coherent and does
not cross forbidden runtime boundaries.

### D170-C Full-Path OBC Comparator Feasibility

Inspect D153-D167 and author/pydsge OBC code paths to decide whether the next
technical branch should be pydsge-internal exact-spell replay, Dynare/OccBin
comparator, or formal approximation-only boundary. No effect-size validation
may be claimed without a whole-path lower-bound pass.

### D170-D Report Gate Refresh Or Blocked Readout

If all scientific gates pass, refresh the D168 monograph and compile a new
committee PDF. If any gate remains blocked, write a committee-submission
blocked readout and do not claim final report readiness.

## Allowed

- Package-local scripts, copies, diagnostics, and reports.
- Bounded pydsge/Dynare probes that use existing local environments and do not
  edit source YAML/data/model files.
- Source/code inspection.
- Claude read-only review if useful and available.
- Git tracking of newly generated evidence.

## Forbidden

- Source YAML/data/model edits.
- Upstream library edits.
- Branch deletion.
- Unbounded posterior/MCMC.
- Shock extraction/counterfactual claims unless their gates pass.
- Published-paper-error claims.
- Committee-ready/final-BGS claims unless all declared gates pass.

## Closure Rule

At phase close, produce either:

```text
D170_COMMITTEE_SUBMISSION_CANDIDATE_READY
```

only if all scientific and PDF/report gates pass, or:

```text
D170_COMMITTEE_SUBMISSION_STILL_BLOCKED_WITH_EXACT_GATE_LEDGER
```

with precise remaining blockers and next source-backed nodes. The latter is a
phase close, not overall goal completion.
