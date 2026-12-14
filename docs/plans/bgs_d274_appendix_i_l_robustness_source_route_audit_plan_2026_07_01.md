# BGS D274 Appendix I--L Robustness Source-Route Audit Plan

Date: 2026-07-01

## Objective

Continue the active final scientific BGS replication goal by resolving the
remaining robustness/model-extension appendix lane into a defensible route
classification. The target objects are Appendix I endogenous-QE robustness,
Appendix J pre-crisis-sample robustness, Appendix K extended-sample robustness,
and Appendix L borrowing-household extension.

The purpose is not to regenerate robustness figures from the baseline sampler.
The purpose is to determine, from the official appendix, captured author code,
captured author outputs, local source records, and a bounded public repository
check, which I--L objects are reproducible with available artifacts and which
require unavailable model variants, sampler objects, or author scripts.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | The baseline sampler is for the exogenous-QE benchmark. Appendix I changes QE rules, J changes sample/observables, K changes the sample, and L changes the household/bank model. Baseline draws cannot certify I--L. |
| proxy metric | A baseline counterfactual or IRF with renamed labels is not evidence for I--L. Every route must have the correct model/sample/output provenance. |
| missing stop condition | Stop a lane as source-blocked when the required model variant or sampler is absent after local source and bounded public author-repo inspection. |
| hidden assumption | The public readme states that only baseline scripts and baseline sampler files are provided for exact replication unless additional large outputs are separately available. Treat absent robustness outputs as absence from available public package, not proof that no private files exist. |
| stale context | D270-D273 closed or narrowed main tables, main figures, and several mechanism appendix objects. D274 should update only the I--L robustness status. |
| environment mismatch | No runtime is needed unless a correct route exists. If a route is found, runtime must be bounded and use package-local copies. |
| unfair comparison | Do not judge published I--L values against a different object. If only baseline evidence exists, classify it as not comparable. |

Audit verdict: proceed with source-route inspection and write a precise
certificate. Do not run robustness computations unless a same-object route is
found.

## Evidence Contract

Scientific question:

Can the robustness/model-extension appendix objects I--L be independently
replicated, bounded, or honestly source-blocked using the artifacts available in
the current project and public author repository?

Baseline/comparator:

- official RES Appendix I--L text and captions;
- captured author repository listing/readme/code witnesses;
- captured author output files, especially baseline sampler/meta/res objects;
- local historical BGS work that mentions endogenous QE, no-CBL/pre-crisis, or
  borrowing-household branches.

Primary criterion:

Produce a route matrix that, for each appendix object, states:

- official object and required model/sample change;
- required artifact class;
- available local or public artifact evidence;
- reproducibility status;
- exact nonclaim boundary;
- next source-backed action if the committee requires that object.

Veto diagnostics:

- using the baseline exogenous-QE sampler to claim Appendix I, J, K, or L
  identity;
- treating missing public scripts as proof that the published result is false;
- treating local diagnostic activated-QE branches as published Appendix I
  replication;
- omitting sample-window or observable changes for J/K;
- omitting the household-structure change for L.

Explanatory diagnostics:

- whether the captured YAML contains latent parameters or equations relevant to
  Appendix I;
- whether local historical D35/D48/D49 activated-QE diagnostics demonstrate
  only mechanics and not posterior robustness;
- whether any local `h5`, `npz`, `mat`, YAML, or Python file appears to
  contain robustness-variant outputs.

Nonclaims:

- D274 does not validate or invalidate Appendix I--L results;
- D274 does not choose the final full-BGS surface;
- D274 does not close exact OBC validation or matched pydsge/Dynare code;
- D274 does not claim absence of private author materials.

## Execution

1. Capture or cite the current public author repository listing for `qe_bgs/code`
   if network access succeeds; otherwise record the access blocker and use the
   existing captured listing.
2. Inspect captured author code witnesses and output-object inventory.
3. Inspect official Appendix I--L text for required model/sample changes and
   figure/table requirements.
4. Inspect local historical artifacts for any same-object robustness route.
5. Write a D274 route matrix and phase result.
6. Patch the monograph only if D274 materially changes the final scientific
   blocker list or reader-facing robustness status.
