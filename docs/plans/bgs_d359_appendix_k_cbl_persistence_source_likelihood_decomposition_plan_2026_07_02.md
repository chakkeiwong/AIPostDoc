# BGS D359 Plan: Appendix K CBL/Persistence Source And Likelihood Decomposition

Date: 2026-07-02

## Objective

Determine why the D357 Appendix K source-root-guarded candidate still has
positive local-cloud pressure in `sig_cbl`, persistence dimensions, and
`mean_term_spread`. Classify the pressure as:

1. source/YAML prior or calibration mismatch;
2. extended-sample data/observable pressure;
3. missing same-object Appendix K posterior/output artifact;
4. ordinary unfinished pre-mode construction.

This phase is source and diagnostic decomposition only. It does not run MCMC,
posterior sampling, covariance construction, counterfactuals, Appendix table or
figure replication, or source YAML/data edits.

## Starting Evidence

- D357 best Appendix K candidate:
  `published_named_roots_sigl_0.1_d356`, final lprob about `-1168.1961`.
- D357 final cloud is finite but still locally improvable:
  `102/102` finite evaluated cloud points, improvement rate about `0.451`,
  best gain about `1.9034`.
- Top D357 remaining directions:
  `sig_cbl:plus`, `rho_z:plus`, `mean_term_spread:plus`, `zeta_p:plus`,
  `rho_g:plus`, `trend:minus`, `LEV:minus`, `sig_p:minus`, `h:plus`,
  `sig_w:plus`, `psi:plus`, `lamb_cbl:minus`.
- D355 supersedes the old D354 Appendix K root-gap failure; do not use D354 as
  final evidence.

## Evidence Contract

Question: Does the D357 Appendix K cloud pressure point to a source/code/data
mismatch that should create a new repair node, or does it simply indicate that
the current source-root-guarded candidate is not yet a mode?

Baseline/comparator: D357 final candidate and final cloud rows, compared with
captured source YAML/data/prior structure and available D304--D357 Appendix K
construction artifacts.

Primary classification criterion:

- If top gains are mostly likelihood gains with small or adverse prior changes,
  classify as data/observable or pre-mode pressure.
- If top gains are mostly prior gains, classify as prior-center/support mismatch
  or candidate-not-at-prior issue.
- If top gains correspond to source/YAML disagreement, missing prior rows,
  wrong observable inclusion, wrong data window, or known Appendix K source
  requirement, create explicit source-backed repair node.
- If no source/code mismatch is found, preserve the pre-sampler blocker and
  choose a next bounded runtime node only as unfinished mode construction.

Veto diagnostics:

- Treating a finite source-root-guarded candidate as a posterior mode.
- Treating one-dimensional cloud gains as proof of paper error.
- Running blind continuation before source/prior/data decomposition.
- Editing source YAML/data/model files.
- Crossing into MCMC, covariance, or Appendix-output replication.

Explanatory diagnostics:

- D357 top-direction prior/likelihood gain split.
- Candidate parameter values versus YAML prior centers and support.
- Extended-sample CBL observable summary when available.
- Whether `sig_cbl` is an estimated standard deviation or transformed shock
  scale in the local pydsge parameterization.

Nonclaims:

- D359 does not certify posterior mode, covariance, sampler readiness,
  same-variant Appendix K table/figure replication, final BGS recovery, or paper
  error.

Preserved artifacts:

- D359 plan, diagnostic script, TSV/JSON summaries, node card if a source-backed
  node is created, and phase result under the durable foundation corpus.

## Skeptical Plan Audit

Wrong baseline risk: The D357 local cloud, not D341 or D354, is the live
Appendix K evidence. Mitigation: read D357 final cloud and candidate JSON
directly.

Proxy-metric risk: A positive cloud gain is not a posterior-mode certificate or
paper-error proof. Mitigation: use gains only for decomposition and node
selection.

Hidden-assumption risk: pydsge parameter names may be transformed relative to
paper symbols. Mitigation: record local parameter names and values exactly, and
avoid interpreting transformations beyond inspected code/YAML.

Environment risk: pydsge imports need the BGS py38 environment plus local
`MPLCONFIGDIR` and `NUMBA_CACHE_DIR`. Mitigation: use the known
`/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python` only if runtime is
needed; start with TSV/YAML/source inspection.

Artifact-answer risk: A new runtime script that only produces another improved
candidate would not answer the question. Mitigation: the required artifact is a
decomposition/classification table and result note.

Audit verdict: pass. Execute source/prior/data decomposition first; run bounded
runtime only if needed to fill a decomposition cell.

## Planned Steps

1. Inspect D357 final cloud rows and split top-direction gains into prior and
   likelihood components.
2. Inspect D357 candidate JSON for current values of `sig_cbl`, `rho_z`,
   `rho_g`, `mean_term_spread`, `lamb_cbl`, roots, and related dimensions.
3. Locate the Appendix K local YAML/data path from D304--D357 construction
   records and inspect prior/observable/data-window evidence.
4. Write a D359 source/prior/data diagnostic script if structured extraction is
   needed.
5. Produce a route matrix:
   source repair node, data/observable node, or unfinished mode-construction
   node.
6. Write the phase result and, if needed, patch the report/gap ledger with a
   concise blocker refinement.

## Stop Conditions

- Stop if required Appendix K local YAML/data artifacts cannot be located after
  local `rg` inspection; record exact missing paths.
- Stop before runtime if source/prior/data inspection already classifies the
  pressure enough for the next node.
- Stop if runtime import fails in the approved BGS py38 environment; record the
  exact blocker and continue with static evidence only.
