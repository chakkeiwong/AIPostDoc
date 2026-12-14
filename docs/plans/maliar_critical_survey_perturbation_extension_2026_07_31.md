# Maliar Critical Survey Perturbation Extension Plan

Date: 2026-07-31

Status: `PERTURBATION_EXTENDED_CRITICAL_SURVEY_HUMAN_READER_PENDING`

Scope: public literature retrieval, technical reading, mathematical exposition,
critical synthesis, and revision of the existing Maliar critical-survey
TeX/PDF. This plan does not authorize implementation in `dsge_hmc`, neural
training, solver execution, GPU work, likelihood or HMC runs, default changes,
commit, push, or publication.

## Research Question

What does perturbation theory actually approximate in dynamic economic models;
how have higher order, pruning, alternative expansion points, deterministic
paths, regime-specific local solutions, high-dimensional representations, and
perturbation--projection hybrids extended its useful domain; which of those
ideas are already present in `dsge_hmc`; and which remaining constructions
could supply a broader, source-grounded training surface for a Maliar-style
neural solver without pretending that a collection of local Taylor expansions
is a certified global solution?

## Reader Contract

The target reader is a macroeconomist who knows Taylor expansion and dynamic
programming but has not studied perturbation algorithms. From the revised
survey alone, the reader must be able to:

1. derive the distinction between perturbation order in states and in shock
   scale;
2. explain certainty equivalence at first order and the role of second-order
   curvature and volatility corrections;
3. explain why naive higher-order simulation can create explosive sample paths
   and what pruning changes;
4. distinguish local accuracy, stability of simulated moments, and global
   equilibrium accuracy;
5. compare steady-state, risky-steady-state, pathwise, regime-specific,
   multi-center, and projection-corrected expansions;
6. explain how perturbation is extended to heterogeneous-agent and
   Markov-switching models;
7. state exactly what the current `dsge_hmc` perturbation teacher already
   supplies;
8. design a perturbation-informed neural target that uses local information
   only where it is admissible and learns a residual correction elsewhere;
9. identify the diagnostics that prevent teacher error from being inherited by
   the neural policy; and
10. distinguish a broader training scaffold from a global-solution claim.

## Baseline And Code Boundary

The code baseline is `dsge_hmc` commit
`4da47bb027d6b019d607b4c2f40af8ff8aef3d36`. It includes:

- first- and second-order SGU-style perturbation coefficients;
- stochastic steady-state shifts and curvature tensors;
- pruning-aware downstream state-space/filter use;
- perturbation-domain diagnostics over parameter rows;
- perturbation-supervised neural pretraining with a first-order curriculum;
- local coefficient and residual-jet diagnostics; and
- a documented pathwise semi-global perturbation-jet comparator.

The survey must not propose these features as new. It must inspect whether
their implemented scope matches the relevant literature and treat the code as
an implementation witness, not as mathematical authority.

## Evidence Contract

### Exact baseline ladder

1. first-order perturbation about one deterministic steady state;
2. the current second-order/pruned `dsge_hmc` teacher and pretraining path;
3. one source-faithful broader perturbation construction at a time;
4. a perturbation-informed neural correction design; and
5. an independently validated global or high-accuracy reference where a
   tractable model permits one.

### Literature pass criterion

The revised rendered survey must:

- teach perturbation before using it as a comparator or training proposal;
- technically inspect every central paper or mark a precise access boundary;
- organize the history by the failure each extension repairs;
- compare methods on expansion object, center/path/regime, retained order,
  simulation rule, domain, constraint treatment, dimensional scaling,
  diagnostics, and evidence;
- distinguish source claims, mathematical consequences, code evidence, and
  untested synthesis;
- state which apparently relevant literatures are irrelevant and why; and
- revise the final improvement order so perturbation-based proposals follow
  from this evidence rather than from the existence of local code.

### Scientific criterion for a future implementation

A broader perturbation teacher would remain viable only if, at matched
computational budget and across declared state and parameter strata, the
resulting neural policy improves fresh equilibrium residuals and policy/value
error against an independent accurate reference where available. Lower
supervised teacher loss, closer perturbation coefficients, smoother gradients,
or more training points cannot promote it by themselves.

### Vetoes

- the current baseline is described as only first- or second-order while
  ignoring pruning, domain diagnostics, pretraining, residual jets, or pathwise
  comparison already present;
- perturbation order is treated as a global-accuracy guarantee;
- pruning is described as correcting truncation error rather than controlling
  simulation artifacts and preserving perturbation order;
- a risky steady state, deterministic path, regime patch, or multi-center
  expansion is called global without a declared coverage and validation
  domain;
- agreement with a perturbation teacher becomes evidence of equilibrium
  correctness;
- a local Taylor target is imposed where its residual, conditioning, regime,
  feasibility, or remainder diagnostics fail;
- model, normalization, transformation, order, shock scale, or budget changes
  are hidden in a comparison;
- an inaccessible or metadata-only source supports a technical claim;
- cross-domain mixture-of-experts, distillation, or adaptive-sampling work is
  treated as direct economic-solver evidence;
- a proposed correction changes the equilibrium target without saying so; or
- author review, compilation, page count, source count, or ledger validation is
  called human acceptance.

### Explanatory-only diagnostics

Perturbation coefficient agreement, teacher fit, Taylor-term magnitude,
condition numbers, spectral radius, domain-classifier status, local residuals,
source counts, citation counts, page counts, and compile status diagnose the
construction. None alone establishes global solution quality or neural
promotion.

### What will not be concluded

The extension will not establish convergence of a multi-center or pathwise
scheme, a global solution, a superior neural solver, a valid likelihood or
posterior, a new default, implementation readiness, or universal literature
completeness.

## Literature Families And Central Questions

| Family | Central questions |
| --- | --- |
| Perturbation foundations | What is expanded, around which point, in which variables, and under which regularity and determinacy conditions? |
| Second and higher order | Which curvature, risk, welfare, and moment terms appear; how are tensors and shock-scale terms normalized? |
| Pruning | Why do higher-order recursive simulations create spurious explosive terms, and what exactly does pruning retain or discard? |
| Accuracy and transformations | How do variable choice, scaling, model nonlinearity, and distance from the center govern approximation error? |
| Alternative centers | What changes at a risky steady state or an endogenous local center? |
| Deterministic-path/semi-global methods | How does expansion around a transition path widen the useful state region, and what remains local? |
| Regime and occasionally binding methods | Can piecewise local solutions cover distinct regimes without smoothing away the boundary? |
| High-dimensional and heterogeneous-agent perturbation | Which distributional directions are reduced or differentiated, and what global behavior remains unrepresented? |
| Taylor projection and local--global hybrids | How are local derivatives recomputed or corrected across the state space by residual conditions? |
| Perturbation-informed neural learning | Should the network imitate levels, jets, residual-corrected policies, or a gated correction to local teachers? |

Sources outside these families must receive an explicit relevance disposition.
Generic neural distillation, mixture-of-experts, PINN sampling, polynomial chaos,
Volterra series, asymptotics unrelated to recursive economic equilibrium, and
filtering papers without solution-method content are supporting or irrelevant
unless a concrete mathematical bridge is inspected.

## Proposed Reader-Facing Revision

Insert a new Part after the existing classical-method Part:

1. why a local Taylor solution is attractive;
2. the first- and second-order construction on one running dynamic model;
3. what higher orders add and why naive simulation fails;
4. pruning and the difference between stable simulation and global accuracy;
5. how alternative centers, deterministic paths, and regimes move the local
   neighborhood;
6. how perturbation scales to heterogeneous-agent and switching models;
7. Taylor projection and multi-center constructions as local--global hybrids;
8. the exact `dsge_hmc` baseline; and
9. a literature-derived perturbation-to-neural design.

The later synthesis and improvement Part must then be revised. Perturbation
will enter the common method comparison only after it has been taught. The
final agenda will distinguish:

- better local teacher;
- broader set of admissible local teachers;
- gating/blending across teachers;
- residual correction outside teacher validity;
- independent global validation; and
- downstream parameter conditioning as a separate problem.

## Candidate Synthesis To Test Against The Literature

The leading untested design is a **gated perturbation atlas plus neural
correction**:

\[
g(s,\vartheta)
=
\sum_{k=1}^{K} \omega_k(s,\vartheta)
  \left[P_k(s,\vartheta)+\Delta_k(s,\vartheta)\right]
+\omega_0(s,\vartheta)g_{\mathrm{free}}(s,\vartheta),
\qquad
\sum_{k=0}^{K}\omega_k=1.
\]

Each `P_k` is a source-defined admissible local perturbation solution around a
steady state, risky steady state, deterministic path, or regime. The weights
must depend on predeclared distance, conditioning, feasibility, regime, and
fresh-residual diagnostics rather than on teacher agreement. The corrections
`Delta_k` are trained against the economic residual, not against the teacher;
`g_free` handles regions in which no local teacher is admissible. This formula
is a synthesis hypothesis, not a literature result or implementation claim.

The survey must compare it with simpler hypotheses before recommending it:

1. current single-center teacher;
2. teacher with higher order/pruning only;
3. one pathwise teacher at residual-selected anchors;
4. multiple hard-switched local teachers;
5. smooth atlas without neural correction;
6. gated atlas plus residual correction; and
7. unconstrained neural solver with the same training states and budget.

## Skeptical Plan Audit

### Wrong baseline

Material flaw found and repaired. The README-level baseline of “first and
second order” was incomplete. The exact baseline now includes pruning-aware
use, perturbation-domain classification, supervised pretraining, local jets,
and pathwise semi-global comparison.

### Proxy promotion

Teacher fit, coefficient parity, local jet agreement, and perturbation-domain
status are explanatory or veto diagnostics. Future promotion requires fresh
equilibrium and independent-reference evidence over a declared domain.

### Missing stop conditions

Drafting stops for any central family whose main source has not been
technically inspected or explicitly access-bounded. A future local teacher is
inadmissible where its deterministic path fails, perturbation systems are
ill-conditioned, feasibility or regime checks fail, or held-out residuals
contradict the local approximation.

### Unfair comparisons

The survey will not rank methods across different models, orders, shock scales,
state transformations, domains, simulation rules, or budgets. A future test
must hold the equilibrium target and training/evaluation budget fixed.

### Hidden assumptions

Smoothness, determinacy, a valid center or path, shock-scale convention,
variable transformation, pruning convention, tensor normalization, regime
coverage, and teacher gating are explicit hypotheses with source provenance.

### Stale context

The 40-page survey is the current author-audited baseline but remains pending a
human verdict. This extension reopens authoring; it cannot inherit or upgrade
that status.

### Artifact fitness

Public source retrieval, technical reading, TeX revision, compilation, and
rendered inspection answer the literature question. Solver implementation,
training, GPU work, and HMC do not and remain excluded.

### Preflight verdict

`PASS_AFTER_BASELINE_CORRECTION`. The plan may execute because the exact local
baseline, evidence roles, continuation vetoes, and nonclaims are now explicit.

## Execution Order

1. freeze the current survey and `dsge_hmc` baseline hashes;
2. run bounded multi-provider perturbation searches and capture every result or
   blocker durably;
3. close depth-one references for the central method families and depth two
   only for imported mathematics or comparisons;
4. retrieve lawful public technical texts and official code where available;
5. write PI-style source notes before drafting substantive claims;
6. build a code-to-literature matrix separating implemented, documented-only,
   absent, and conjectural components;
7. draft the new perturbation Part in teaching order;
8. revise the common comparison, synthesis, improvement order, abstract,
   introduction, conclusion, bibliography, and human-reader questions;
9. compile and inspect every new rendered page and all affected transitions;
10. rerun whole-document source, mathematics, readability, and typography
    checks against the new hashes; and
11. close as `PERTURBATION_EXTENDED_CRITICAL_SURVEY_HUMAN_READER_PENDING`.

## Completion Rule

Execution is complete only when central perturbation papers have been
technically inspected or explicitly bounded; the existing code baseline and
new literature frontier are separated correctly; the new Part teaches the
method before comparison; the perturbation-to-neural proposal has sources,
mechanism, comparator ladder, criterion, vetoes, and falsifiers; affected
survey Parts have been regressed; and the revised PDF has been read
continuously. Human acceptance remains pending.

## Execution Close

The literature and authoring execution completed on 2026-07-31. The final
candidate is a 56-page PDF with SHA-256
`76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43`.
Every page was read continuously in ordered segments of at most six pages. The
final repair corrected the Taylor-projection display and kept the Section 26
synthesis callout together; the affected pages were rendered and reread.

The result note is
`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/11_perturbation_extension/05_reviews/perturbation_extended_survey_final_review_2026_07_31.md`.
This closes author execution only. Independent prepared-reader judgment and PI
acceptance remain required; the no-build gate remains active.
