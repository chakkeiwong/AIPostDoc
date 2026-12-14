# Maliar Linear-Narrative Full Rewrite: Author Review

Date: 2026-07-31

Status: `FAILED_SUMMARY_SUBSTITUTION_NON_AUTHORITATIVE`

> Superseded preservation verdict, 31 July 2026. The 24-page candidate is a
> reader-route prototype, not a full-content rewrite. It removed roughly 63%
> of the frozen report's extracted prose and reduced 64 source equation labels
> to 37 candidate labels. Retaining 38 citation families did not preserve the
> associated arguments, derivations, and qualifications. The preservation and
> decision claims below are retained as a record of the failed audit standard;
> they must not be used to certify the replacement survey.

## Candidate

- TeX: `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_linear_narrative_survey_2026_07_31.tex`
- PDF: `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_linear_narrative_survey_2026_07_31.pdf`
- TeX SHA-256: `05aca7025d37e0b7146000d3f07e2c522fb7edb91c507c3a186ca32083bb2b45`
- PDF SHA-256: `0422bc56e3e7ee9ab9254b2c232f1371d7509f044647d1d613a782c6d7506b6a`
- Bibliography SHA-256: `498eaff7c9ef9683157bfc895438a4c48ddc6e12fa7f2a267d204f1106ba0da5`
- Protected baseline PDF SHA-256: `76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43`

The protected 56-page baseline was not edited. The eight-page opening remains a
developmental pilot. This candidate is a new full-content route.

## Reader-Facing Change

The manuscript now follows one economic sequence:

```text
constrained household
-> regime switch and functional fixed point
-> classical forecast, projection, simulation, and grid responses
-> local perturbation and its limits
-> Maliar lifetime, Euler, Bellman, and AiO objectives
-> neighboring neural designs
-> integration, coverage, constraint, representation, and validation questions
-> staged perturbation-informed training hypothesis
```

The Maliar household remains the running case. A smooth growth laboratory is
introduced only to expose the standard perturbation center and is explicitly
returned to the constrained household. The perturbation continuation parameter
is `lambda`, distinct from the model's volatility notation `sigma`.

## Scientific Preservation

The candidate retains and explains:

- household timing, budget law, income law, feasibility, Euler condition, Bellman equation, and complementarity;
- the exact Fischer--Burmeister zero relation and its lack of classical differentiability at the origin;
- the gross-return factor in the Bellman derivative and the finding that the paper's displayed ratio omits it relative to its stated transition;
- lifetime, Euler, Bellman, and All-in-One objectives, including conditional independence requirements;
- the constrained Euler and corrected Bellman two-draw objective structures;
- first-, second-, and higher-order perturbation, certainty equivalence, pruning, transformed perturbation, risky centers, deterministic paths, regimes, distributional directions, and Taylor projection;
- the extended-perturbation smooth-model boundary in the ZLB application;
- the source's small-household and Krusell--Smith demonstrations and their evidence limits;
- DEQN, DeepHAM, neural PEA, structured high-dimensional representations, homotopy, and continuous-time neural PDE methods;
- the `dsge_hmc` implemented/documented/absent boundary;
- estimator, state-coverage, constraint, representation, optimization, validation, and parameter-conditioning questions;
- the staged research order and the atlas proposal as a heuristic hypothesis only; and
- public-search limitations and explicit irrelevant-source dispositions in the appendix and durable corpus.

## Equation Disposition Audit

The old source files contain 64 equation labels; the new reader-facing file has
37 newly named displayed-equation labels. This difference is not treated as
silent deletion. The old labels fall into four dispositions:

| Disposition | Examples | Treatment |
|---|---|---|
| Retained with new reader-facing names | `household-objective`, `household-budget`, `household-complementarity`, `aio-identity`, `bellman-realized-residual`, `first_order_policy`, `second_order_policy`, `pruned_recursion`, `taylor_projection_conditions` | Re-derived or restaged in the continuous narrative. |
| Combined into a more useful display | `survey-transition`/`survey-shock`/`survey-feasible`; `conditional-residual`/`population-loss`; `perturb_equilibrium`/`perturb_policy`/`perturb_residual_map`; `state-mixture`/`offdiagonal` | The same relation is displayed once after its economic need is established. |
| Replaced by explicit prose or a stronger equation | `classical-bellman`, `general-markov-model`, `policy-state-loop`, `coverage-nonimp`, `synthesis-loss`, `synthesis-residual`, `aoi-reprise` | The claim is explained in surrounding prose or subsumed by the objective and coverage equations; no premise needed by the reader lives only in a sidecar. |
| Source-side implementation or intermediate labels | `local_teacher_target`, `pathwise_expansion`, `chart_correction_loss`, `perturbation_atlas` and duplicate survey labels | The relevant implementation boundary or atlas hypothesis is retained under the new labels and prose; raw source-side naming is not part of the reader path. |

The audit is a disposition record, not a claim that every old equation has an
identical syntactic counterpart. The scientific test is whether the source
relation, assumptions, and consequence remain understandable in the new
notation. The protected source files remain available for exact lookup.

## Build And Rendering

| Check | Result |
|---|---|
| `latexmk -pdf -interaction=nonstopmode -halt-on-error` | Passed |
| PDF pages | 24 |
| Undefined citations or labels | None |
| Overfull or underfull boxes | None reported |
| Citation families compared with protected baseline | 38 of 38 retained |
| Render inspection | All 24 pages rendered at 120 DPI; contact sheets and page-order text read completed |
| Visuals | Timing loop and policy-boundary figure legible; equations remain near explanatory prose |

These checks establish compilation and typography only. They do not establish
reader comprehension, mathematical truth beyond the checked derivations, or
literature completeness beyond the durable search surface.

## Scientific Verdict

The candidate is `correct` as a reader-facing reconstruction of the checked
source material and `heuristic only` for the perturbation atlas proposal. It is
not an implementation, benchmark, global solution, or solver comparison.

The strongest remaining uncertainty is continuity for a prepared reader: does
the growth laboratory clarify the local perturbation construction without
making the household disappear, and can the reader retain the AiO target while
the neighboring methods are introduced?

## Human Reader Gate

The candidate remains pending. A prepared reader should answer without opening
the source paper:

1. Why is the solution a policy function rather than one number?
2. How do the saving slack and Euler gap encode the two regimes?
3. Why is AiO a product of two independent conditional draws rather than a square of one draw?
4. What exactly is wrong with the displayed Bellman ratio relative to the transition?
5. What does first-order perturbation omit, and what does second order add?
6. Why does pruning not cure a local polynomial's off-center error?
7. Which perturbation variants move the center, path, coordinates, or regime?
8. What does each neighboring neural method change relative to AiO?
9. Which components are already in `dsge_hmc`, and which atlas components are absent?
10. What evidence would make a second perturbation chart worth adding?

Failure or interruption at any point should trigger a repair to the named
location before the candidate is accepted. No human verdict was available in
this execution, so the R1 readability gate remains open.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
|---|---|---|---|---|---|
| Keep candidate for prepared-human reading | Full content is recomposed around one household argument and all 38 baseline citation families remain | No build, citation, or preservation veto remains | Human reconstruction of the full 24-page sequence | Obtain prepared-reader verdict and repair exact interruptions | Global accuracy, superiority, implementation readiness, R1 acceptance |
