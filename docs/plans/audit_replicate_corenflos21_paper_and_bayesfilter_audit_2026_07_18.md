# Corenflos et al. (2021) Paper, Code, and BayesFilter Audit

Date: 2026-07-18  
Lane: Audit-Replicate controller only  
Paper: Corenflos, Thornton, Deligiannidis, and Doucet (2021),
"Differentiable particle filtering via entropy-regularized optimal transport," ICML 2021  
Paper URL: `https://proceedings.mlr.press/v139/corenflos21a/corenflos21a.pdf`  
Status: `audit_complete_with_exact_match_blocked`

## Objective

Audit the paper's mathematical and experimental claims, identify gaps in the
public author code or retained evidence, and compare only the audited,
source-defined object with the closest matching implementation and result in
`/home/chakwong/python/BayesFilter`.

This is an audit and comparison task, not authorization to modify BayesFilter,
promote a default, claim scientific correctness, or claim that a local result
replicates the paper.

## Research Question

Does the retained Corenflos paper/code object match the algorithm and target
implemented in the BayesFilter Corenflos/filterflow lane, and where do paper,
author-code, and local implementation semantics diverge?

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Are the paper's differentiable particle-filter objective, transport/resampling operation, model specification, metrics, and reported target recoverable and aligned with BayesFilter? |
| Baseline | The paper's stated algorithm and any verified public author implementation; BayesFilter is a comparison implementation, not an oracle. |
| Primary audit criterion | Every compared quantity has a paper/source anchor, implementation path, input/data identity, transformation identity, and declared tolerance or qualitative comparison rule. |
| Hard vetoes | Paper or code unavailable; author-code identity unverified; target/model mismatch; hidden data or preprocessing; non-finite/crashed run; comparison uses different object or metric; BayesFilter source mutation. |
| Explanatory diagnostics | File inventories, equation anchors, tensor shapes, dtype/device/JIT settings, runtime logs, RMSE/likelihood summaries, and existing BayesFilter reports. |
| Not concluded | Exact replication, author-runtime identity, posterior correctness, statistical superiority, production readiness, or equivalence from matching labels alone. |

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- |
| Paper PDF as primary source | User-supplied PMLR URL | Network or version mismatch | URL/access row and SHA-256 | source witness |
| Public author repository/package | Paper/code links and bounded public search | Third-party or modified code mistaken for author code | repository identity, commit/tag, file hashes | source hypothesis until verified |
| BayesFilter Corenflos/filterflow lane | Existing local paths and reports | Different estimator, model, or transport route | source-to-code matrix and same-object contract | comparison candidate |
| CPU-only first diagnostics | Small, reproducible, sandbox-safe check | Device-specific behavior hidden | `CUDA_VISIBLE_DEVICES=-1`, dtype/device manifest | reference diagnostic only |
| No new install or broad execution | Current authority and scientific scope | Environment drift or costly run obscures audit | import/metadata checks before runtime | constraint |

## Audit Sequence

1. Capture the paper PDF, metadata, access record, and hash into a durable
   Corenflos corpus under `docs/AIpostdoc/literature/`.
2. Inspect the paper's method, theory, experimental setup, appendices, and
   exact equations/algorithm blocks needed for implementation.
3. Locate and capture only bounded public author-code evidence; record author
   identity, repository/commit, files, hashes, license/access status, and
   missing dependencies. If no author code is available, write an explicit
   access blocker rather than substituting BayesFilter code.
4. Inventory the BayesFilter Corenflos/filterflow implementation and reports
   read-only. Record source files, commits, model, particle count, transport
   regularization, resampling, dtype/device/JIT, random seeds, data, metrics,
   and artifact hashes.
5. Build a paper-to-author-code-to-BayesFilter alignment matrix and gap ledger.
6. Run only the smallest CPU smoke/comparison diagnostic that the evidence
   contract supports. Do not run GPU, HMC, long training, or broad sweeps.
7. Write one consolidated audit result separating: paper facts, author-code
   facts, BayesFilter implementation facts, object mismatches, unresolved
   blockers, and the narrowest justified comparison verdict.

## Required Artifacts

- durable corpus `README.md`, `corpus_manifest.jsonl`, access record, paper PDF,
  and text extract;
- technical paper reading notes with equation/algorithm anchors;
- author-code access/provenance record or explicit blocker certificate;
- BayesFilter read-only inventory and source/result hashes;
- paper-author-code-BayesFilter alignment matrix;
- gap ledger with failure class and overturning evidence;
- optional CPU smoke manifest/result only if the same-object contract passes;
- consolidated audit result note and nonclaim boundary.

## Stop Conditions

- author code cannot be identified and the requested comparison would rely on
  treating BayesFilter as the author implementation;
- paper target, model, data, or metric cannot be bound to the compared object;
- required data or runtime is unavailable and no defensible static comparison
  remains;
- a command would require install, network beyond bounded retrieval, GPU,
  HMC, broad/long compute, source mutation, publication, commit/push, or claim
  promotion.

## Handoff Conditions

Proceed to a same-object CPU comparison only if the paper target and both code
paths have bound model/data/algorithm/metric identities, the comparison command
is short and deterministic, and all required artifacts are retained. Otherwise
close as an audit with explicit gaps and a best available reconstruction.

## Skeptical Preflight And Close

The plan passed skeptical preflight after downgrading "within one standard
deviation" from match evidence to a descriptive compatibility screen. A fresh
stochastic comparison was not run because the pristine author driver is blocked
by an undeclared/missing `pykalman` dependency and the same-object contract
fails on covariance, data, random streams, dtype, and code identity. The
smallest valid runtime action was therefore validate-only readback of the
existing structured BayesFilter result. That readback exposed a stale branch
policy and failed before numerical-payload validation; this is recorded as
BayesFilter gap CF-19 rather than repaired across the repository boundary. The
consolidated close record is:

`docs/AIpostdoc/literature/corenflos_2021_audit_foundation_corpus_2026_07_18/10_report_and_code_package/corenflos21_bayesfilter_audit_result.md`
