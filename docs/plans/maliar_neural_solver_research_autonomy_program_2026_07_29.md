# Maliar Neural-Solver Research-Autonomy Program

Date: 2026-07-29

Status: `PROPOSED_STANDALONE_RESEARCH_LANE`

This program is separate from the industry-DSGE developmental test. It is a
capability experiment for AI Junior PI: can the system turn a published
numerical method into a source-grounded literature survey, identify falsifiable
improvements, implement a fair comparison, and return a readable report with
honest scientific boundaries?

## Research Intent Ledger

### Question

Which principled extensions of the Maliar--Maliar--Winant (2021) stochastic-
gradient residual-learning method improve a neural DSGE solver when the solver
is used as a differentiable component of Bayesian filtering and HMC estimation?

### Candidate mechanism

The baseline is the published method: expectation-form lifetime-reward,
Bellman, or Euler objectives; stochastic-gradient neural approximation;
all-in-one (AiO) expectation construction; and state simulation concentrated on
the ergodic set. The local target is the parameter-conditioned neural solver in
`dsge_hmc`, which adds perturbation warm starts, structural masks, derivative
regularization, residual balancing, and multi-objective training.

### Expected failure modes

- low in-sample residuals but poor held-out economic accuracy;
- AiO variance or dependence errors that distort gradients;
- state/parameter coverage gaps, especially at regime boundaries;
- accurate levels but inaccurate state or parameter derivatives;
- loss balancing that improves one equation while degrading another;
- a solver that looks good in isolation but destabilizes filtering or HMC;
- a claimed improvement that is only a tuning or implementation effect.

### Promotion criterion

A candidate may be promoted only if, relative to the predeclared comparator,
it passes all numerical-validity vetoes and improves the predeclared primary
downstream criterion with multi-seed uncertainty evidence. The first primary
criterion is synthetic-data posterior recovery and likelihood agreement on a
small tractable model; equation residuals, derivative error, runtime, and HMC
efficiency are secondary or explanatory until explicitly promoted by a reviewed
experiment contract.

### Promotion vetoes

Non-finite values, structural-identity violations, failed independent derivative
checks, invalid held-out splits, missing retuning, filter failure, HMC
divergence or non-convergence, target/code mismatch, unrecorded defaults, and
missing run provenance veto promotion. A failed candidate remains a candidate
failure; it does not by itself reject the research direction.

### Continuation vetoes

Stop the lane only for an invalid or corrupted harness, an unresolvable target
or source mismatch, unavailable required evidence, a missing required
diagnostic, a permission boundary such as private/paywalled data or unusually
costly compute, or a human decision boundary on publication/default promotion.

### Non-claims

No result from this program alone establishes global neural-solver correctness,
universal convergence, superiority over all numerical methods, production or
default readiness, posterior validity outside the tested model/data regime, or
AI Junior PI product readiness.

## Evidence Contract

| Item | Frozen contract |
| --- | --- |
| Scientific question | Do Maliar-style solver extensions improve the differentiable DSGE/HMC target? |
| Baseline ladder | Classical tractable reference; fixed-parameter Maliar-style residual solver; current `dsge_hmc` solver; one-at-a-time extensions; combined candidate. |
| Primary pass criterion | Synthetic-data likelihood/posterior recovery against an independently solved reference on the selected small model. |
| Hard veto diagnostics | Non-finite values, invalid identities, derivative mismatch, filter failure, HMC divergence/non-convergence, leakage, missing provenance. |
| Explanatory diagnostics | Residual distributions, derivative errors, state coverage, gradient variance/alignment, runtime, ESS, acceptance, and tail metrics. |
| Statistical requirement | At least three predeclared seeds for exploratory promotion; paired uncertainty intervals or an equivalent reviewed analysis for a ranking claim. |
| Artifact | Durable corpus, equation/code alignment package, experiment plans and manifests, result note, and one reader-facing report. |
| Explicit non-conclusion | Passing a proxy screen does not prove economic solution accuracy or downstream HMC validity. |

## Skeptical Preflight

Before any implementation or material run, audit:

- whether the comparator is the published Maliar method rather than a weak
  convenient baseline;
- whether residual loss, validation loss, or ESS has silently become the
  promotion criterion;
- whether the split between development, held-out, and final data is real;
- whether AiO independence assumptions remain true under variance reduction;
- whether parameter sampling is circularly derived from the target posterior;
- whether the current `dsge_hmc` worktree is dirty and therefore unsuitable as
  an unqualified reproducibility baseline;
- whether the requested command uses the intended TensorFlow/environment and
  whether GPU or long compute authority is available; and
- whether the artifact produced by each phase can answer the stated question.

The preflight passes only after these choices are recorded with provenance,
failure mode, early diagnostic, and promotion status.

## Formal Campaign Network-Access Gate

Public scholarly metadata search is a required dependency of WP1, not an
optional best-effort convenience. A formal campaign must escalate its bounded
provider work to a trusted/network-enabled execution context before sending
the first request. The orchestrator is responsible for making this escalation
part of campaign launch, rather than allowing ResearchAssistant to run in the
ordinary restricted context and silently consume campaign budget there.

The authorized search surface is limited to the public HTTPS endpoints needed
for this corpus: Crossref works and DOI lookup, OpenAlex works and DOI lookup,
Semantic Scholar exact-paper and bounded search endpoints, and the arXiv API,
search, and source-identity endpoints.

The formal launch sequence is:

1. Record the topic-contract hash, exact endpoint allowlist, request/record/
   byte caps, timeout, output directory, and non-claims.
2. Request trusted/network-enabled execution for that packet. Do not run the
   provider campaign in the restricted context as a substitute.
3. Run one exact-identifier canary per relevant provider using the Maliar DOI
   or another already-resolved identifier. Persist HTTP status, endpoint,
   response identity, exception class/category, retry metadata, and access
   time.
4. Only a passing canary unlocks bounded discovery and citation-closure
   requests. Write repaired results to a new campaign directory; preserve
   earlier blocked bundles as historical evidence.
5. If trusted execution is unavailable or denied, record
   `execution_context_blocked`, consume no provider budget, and leave WP1
   closure incomplete. Do not translate a restricted-context `URLError` into
   `provider_unavailable` or `zero_candidates`.

Provider outcomes must remain distinct:

| Outcome | Meaning | Campaign action |
| --- | --- | --- |
| `available` / `empty` with HTTP response | Provider was reached; zero records may be a valid query result | Continue under the evidence contract |
| `capped` | Provider was reached but a declared cap binds | Preserve the cap and continue only within budget |
| `rate_limited` (for example HTTP 429) | Provider was reached but asks for throttling | Use bounded retry/backoff or an exact-identifier fallback; never call it absent |
| `transport_failed` with classified cause | Trusted execution reached the endpoint attempt but DNS, proxy, TLS, timeout, or connection failed | Record the cause and apply the declared retry/stop rule |
| `execution_context_blocked` | The campaign never received permission to use the network-enabled context | Stop before provider-budget consumption and request escalation |

This gate does not authorize private or paywalled access, credentials,
unusually large downloads, package installation, publication, or model/runtime
execution. Those remain separate authority boundaries. It authorizes only the
small, public, read-only search needed for the formal literature campaign.

## Known ResearchAssistant Repair Queue

The following are bounded implementation repairs identified by the canary and
historical campaign audit. They do not change the scientific question or the
source-fidelity gate:

| Repair | Required behavior | Status |
| --- | --- | --- |
| Transport diagnostics | Preserve HTTP code, exception class, nested reason/category, timeout, endpoint, and retry metadata; distinguish typed provider outcomes | Implemented and live-canary validated in isolated v2 provider path |
| Exact seed/provider access | Prefer exact DOI/paper lookup for resolved seeds; use bounded broad search with explicit 429 handling and circuit breaking | Implemented in v3 campaign; Maliar exact authority retained |
| Relevance policy | Keep metadata as nomination evidence only; require strong evidence or explicit review before candidate inclusion | Implemented with held-out limit: 5/8 descriptive routing agreement; no threshold promotion |
| Artifact paths | Bind campaign outputs to a writable corpus path | Implemented and replay-validated in fresh campaign directory |
| Historical preservation | Never rewrite restricted-context bundles; retain versioned legacy replay | Implemented; v1/v2 historical semantics preserved read-only |

These repairs are expected to be tractable. They cannot by themselves support
technical claims, literature completeness, or method superiority; those still
require source inspection, MathDevMCP reconstruction, and the downstream
evidence contract.

## Canonical Workspace And Handoffs

Use one canonical corpus root in DynareMCP:

`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/`

with the required durable-corpus subdirectories `00_seed_papers` through
`09_reviews`. Keep the program plan, experiment notes, and final report in
DynareMCP. Keep implementation changes and run artifacts in a dedicated
`dsge_hmc` worktree or an explicitly fingerprinted branch; do not overwrite
unrelated dirty work.

The handoff chain is:

```text
ResearchAssistant source/citation package
  -> MathDevMCP source/equation/derivation package
  -> DynareMCP research question, evidence contract, and experiment package
  -> dsge_hmc implementation and controlled runs
  -> DynareMCP result synthesis and reader-facing report
  -> independent mathematical, reader, and PI decision review
```

## Repository Responsibilities

### ResearchAssistant: literature and source authority

ResearchAssistant owns discovery and durable source provenance, not numerical
truth or final scientific claims.

Required outputs:

- topic contract and bounded search facets;
- `corpus_manifest.jsonl` with stable identifiers, URLs, local paths or access
  blockers, hashes/access hashes, roles, citation relations, technical reading
  status, and non-claim boundaries;
- citation graph and bounded depth-0/depth-1/depth-2 closure;
- primary paper, supplement, official notebook/code, and closest competing
  methods;
- PI-style technical reading notes covering assumptions, timing, equations,
  estimator logic, algorithm, validation, limitations, and project mapping;
- source-supported claim, omission-risk, and candidate-method ledgers;
- a source-attributed survey evidence bundle.

ResearchAssistant must not promote title metadata, citation counts, source
availability, or an automated survey score into scientific support.

### MathDevMCP: mathematical and implementation witness

MathDevMCP owns bounded mathematical extraction, derivation obligations, and
source-to-code alignment. Its output is evidence and review, not publication
authority.

Required outputs:

- source-led study copy of the Maliar equation/algorithm sequence;
- equation inventory with exact source locations, notation IDs, assumptions,
  estimator status, and display locations;
- derivation-obligation ledger for lifetime reward, Bellman, Euler, AiO, KKT or
  Fischer--Burmeister terms, and any derivative claims;
- audit of the local risky-debt lecture note and the published source for
  source compression, missing assumptions, and nonlinear-AiO limitations;
- `source_latex_code_alignment_matrix.md` mapping published equations to the
  local `dsge_hmc` objective, sampling, network, derivative, and validation
  paths;
- independent review packets for any mathematical target or default change.

MathDevMCP may use SymPy, numerical probes, or other specialist backends as
diagnostics, but must label parser output, structural matches, and numerical
checks as non-certifying unless a scoped certifying backend applies.

### DynareMCP and AI Junior PI: orchestration, synthesis, and decision ledger

This repository owns the research autonomy experiment itself:

- freeze the research question, target reader, evidence contract, and
  non-claims;
- coordinate the two repositories and preserve handoff hashes;
- inspect the implementation against the source package;
- choose the smallest discriminating benchmark and candidate set;
- write experiment plans, default/assumption audits, pre-mortems, and run
  manifests;
- keep engineering correctness, numerical validity, and scientific
  interpretation in separate ledgers;
- synthesize the result into one linear scholarly narrative;
- obtain independent mathematical and human-reader verdicts; and
- record the final decision, strongest alternative explanation, falsifier, and
  next justified action.

DynareMCP does not treat ResearchAssistant or MathDevMCP output as an oracle,
and does not claim a training or publication result from a clean command,
coverage count, equation count, or compiled PDF.

### dsge_hmc: controlled implementation and downstream evidence

The actual numerical implementation belongs in `dsge_hmc`, under a dedicated
worktree/branch and the unchanged experiment contract. It owns:

- baseline Maliar-style training adapter;
- candidate extensions and ablations;
- development/validation/held-out data separation;
- multi-seed training and checkpoint provenance;
- independent reference comparison;
- derivative, filter, likelihood, and HMC diagnostics; and
- machine-readable run manifests.

No candidate is promoted from `dsge_hmc` without the DynareMCP evidence and
review gates.

## Proposed Work Packages

### WP0: capability and scope freeze

Create a standalone mission identity, reader contract, research-question
ledger, evidence contract, and source/code workspace. Confirm that industry-
DSGE mission files are untouched and that the `dsge_hmc` baseline worktree is
fingerprinted before edits.

Gate: a reader can state the question, comparator, primary criterion, vetoes,
and non-claims in under two minutes.

### WP1: durable literature and foundation corpus

ResearchAssistant runs bounded discovery from the supplied Maliar paper and
official code/notebook records, then closes technically relevant citations.
Inspect the original method, its predecessors, competing solver families,
neural DSGE methods, differentiable state-space/HMC methods, and relevant
variance-reduction, adaptive-sampling, derivative-learning, and constrained
optimization work.

Gate: citation closure and source-format technical reading pass; no method
ranking is made from metadata.

### WP2: source-led mathematical reconstruction

MathDevMCP reconstructs the canonical equation and algorithm sequence before
local extensions. Audit the AiO estimator conditions and distinguish exact
identities, unbiased estimators, finite-sample approximations, and diagnostic
heuristics.

Gate: every important claim used by the proposed study has a source anchor,
notation mapping, derivation status, and code-alignment or no-code reason.

### WP3: local implementation and target audit

DynareMCP maps WP2 to the current `dsge_hmc` solver. Record what is genuinely
Maliar-style and what is already an extension: perturbation pretraining,
parameter conditioning, reparameterization, structural masks, Sobolev terms,
residual balancing, multi-objective updates, and downstream coefficient
extraction.

Gate: a target-alignment report proves that the proposed comparator computes the
claimed quantity and does not silently substitute a different objective.

### WP4: canonical baseline reproduction

Use the smallest tractable model first, preferably SmallNK with an independent
perturbation/reference solution. Reproduce the fixed-parameter Maliar-style
baseline before testing enhancements; then test the parameter-conditioned
current solver under the same data, seeds, budgets, and held-out protocol.

Gate: baseline trains reproducibly, reference diagnostics are finite, and all
required downstream checks are available. A proxy-only pass does not unlock
promotion.

Current status: the WP4 AiO estimator-equivalence diagnostic passed. The WP3
target split is resolved for experiment labeling: the active neural
nonlinear-Euler/Jensen residual is wrong relative to the canonical/Dynare
target, but is preserved as a named alternative. An isolated commit-pinned
snapshot repaired the explicit graph signature and avoided the pfor path with
finite differences; the 200-epoch smoke and 1,000-epoch three-seed calibration
passed engineering screens on both named branches. Shared-repository
integration, target-accuracy evidence, and scientific promotion remain open.

### WP5: hypothesis ladder and ablations

Select no more than three improvement families after WP1--WP3 evidence. The
initial candidate set should cover distinct mechanisms, for example:

1. variance-reduced but AiO-valid integration/sampling;
2. adaptive state/parameter coverage with boundary stress points; and
3. derivative-aware or constraint-aware training targeted at HMC.

Optimizer/MOO and perturbation-correction variants may be included only when
the source and implementation audits identify them as discriminating rather
than as generic tuning.

Gate: each candidate has one mechanism, one changed component, one expected
failure mode, and one falsifier. No combined candidate is tested before the
one-at-a-time ablations.

### WP6: downstream differentiable-estimation validation

For candidates that survive WP5, evaluate the actual target: likelihood and
posterior recovery on synthetic data, filter stability, state/parameter
derivative agreement, HMC divergences, R-hat/ESS, and agreement with an
independent reference. Use multi-seed paired comparisons and report uncertainty
before ranking candidates.

Gate: numerical vetoes pass and any ranking is supported by declared
uncertainty; otherwise report viable candidates as statistically
indistinguishable or reject them under the hard screen.

### WP7: linear report and capability verdict

Write one report that teaches the puzzle, the published method, the extensions,
the experimental design, the evidence, and the remaining uncertainty in a
single argument. Do not create a readable summary followed by an unreadable
technical dump. Include the decision table, inference-status table, run
manifest, source/code alignment, and explicit non-claims as supporting sidecars
while keeping all premises needed for the argument in the report itself.

Obtain three separate verdicts:

- mathematical/source fidelity from MathDevMCP plus independent review;
- whole-report comprehension from a low-context human reader; and
- PI decision on whether the result supports a research direction or
  publication draft.

The final capability verdict answers whether AI Junior PI independently
converted a paper into a coherent, falsifiable, reproducible research program;
it does not infer autonomy from artifact volume.

## Initial Candidate Method Families

These are hypotheses, not defaults:

| Family | Mechanism under test | Early diagnostic | Likely veto |
| --- | --- | --- | --- |
| Variance reduction | Lower gradient noise without invalidating AiO independence | paired gradient mean/variance and estimator-bias check | dependence or target change |
| Adaptive coverage | Spend samples on ergodic, posterior, and boundary regions | coverage map and held-out regional residuals | circular posterior leakage |
| Derivative-aware training | Optimize state/parameter sensitivities relevant to HMC | independent Jacobian/Hessian checks | better levels but worse derivatives |
| Constraint/regime handling | Hard constraints plus Bellman/KKT treatment at kinks | region-wise residuals and regime classification | smooth interior fit hides boundary failure |
| Objective aggregation | Separate residual families and aggregate gradients fairly | gradient cosine/scale and Pareto diagnostics | one objective is starved |

The final selected set must be justified by the literature and target audit,
not by convenience or inherited defaults. The three initial ResearchAssistant
campaigns for these families are preserved as historical restricted-context
attempts. They are not valid evidence of provider absence or zero candidates.
The network-access and repaired-campaign gates passed. The table remains a
hypothesis register because technical source inspection defines mechanisms but
no target-specific comparison has been executed.

## Run Manifest Requirements

Every serious run records the git commit and worktree status, exact command,
environment, CPU/GPU status, data and source hashes, seeds, wall time,
checkpoint/output paths, plan path, result path, and all default choices. GPU,
large downloads, package installs, long runs, publication, default promotion,
and commit/push remain explicit authority boundaries. A formal public-provider
campaign additionally records the network-access escalation decision, canary
result, endpoint allowlist, request caps, and per-provider failure category.

## Immediate Next Action

Do not run another broad campaign or train. The ResearchAssistant correctness
repair is implemented and live-validated in the isolated worktree; the final
complete suite passed `1900` tests with unchanged Git status. Held-out relevance
remains limited at 5/8 descriptive agreement. The bounded source pass now has a
technical direct comparator (DEQN), a downstream solver/estimation source
(Kase), a differentiable-filter audit (Corenflos), and a pseudo-marginal HMC
target source (Alenlov--Doucet--Lindsten). The next decision surface is
`docs/plans/maliar_target_specific_comparison_plan_2026_07_30.md`, which remains
unexecuted and requires separate `dsge_hmc` worktree/compute authority.
