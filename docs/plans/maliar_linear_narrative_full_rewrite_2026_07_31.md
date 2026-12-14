# Maliar Linear-Narrative Full Rewrite

Date: 2026-07-31

Status: `PROVISIONAL_FULL_CONTENT_CANDIDATE_HUMAN_READER_PENDING`

## Research And Writing Question

Can the literature around Maliar, Maliar, and Winant be taught as one
continuous economics argument, while preserving the source-grounded equations,
perturbation literature, source dispositions, and the exact boundary between
the published method and proposed improvements?

## Target Reader

A macroeconomist who knows dynamic programming, Euler equations, and Taylor
expansions, but has not studied neural solution methods or higher-order
perturbation in detail. The reader should be able to follow the Maliar household
without reopening the paper, understand AiO mathematically, and explain why a
perturbation-informed neural training surface is a hypothesis rather than a
global-solution theorem.

## Protected Baseline

The frozen 56-page survey remains the scientific-content baseline:

`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/11_perturbation_extension/05_reviews/frozen_56_page_pre_narrative_rewrite/`

Its PDF hash is `76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43`.
The eight-page opening pilot is a provisional voice experiment, not an
accepted whole-document template.

## Argument Spine

The household begins with one recurring choice. The borrowing limit reveals a
regime switch; uncertainty makes the policy a functional fixed point; classical
methods solve different parts of that fixed point; perturbation supplies local
derivative information but not broad coverage; Maliar turns lifetime, Euler,
and Bellman characterizations into stochastic neural objectives; AiO repairs a
specific nested conditional-mean target; neighboring methods change state
coverage, representation, or equilibrium target; the improvement question is
therefore how to combine local information with fresh residual and feasibility
evidence without treating a local teacher as global truth.

## Evidence Contract

- Primary question: does the rewritten document make that causal and
  mathematical sequence reconstructible in one reading path?
- Comparator: the protected 56-page content baseline, with its equations,
  source findings, access boundaries, and implementation boundary preserved.
- Pass criterion: the rendered candidate teaches the household, perturbation,
  AiO, competing methods, and proposed research order without requiring the
  original paper or a technical appendix for a premise needed in the body.
- Vetoes: lost checked equation or source finding; unexplained model switch;
  source-by-source taxonomy replacing the argument; visible workflow language
  in ordinary economics prose; broken rendering; or a claim of acceptance
  before human reading.
- Explanatory diagnostics: heading count, page count, warning-word counts,
  equation count, and structural inventories. They cannot certify readability.
- Not concluded: global accuracy, solver superiority, implementation readiness,
  downstream HMC validity, or R1 acceptance.
- Preserving artifact: the new TeX/PDF, this plan, an author review, and a
  content-preservation audit against the protected baseline.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion |
|---|---|---|---|---|---|
| Maliar constrained household as running case | Seed paper and prior pilot | It contains timing, expectations, complementarity, AiO, and neural objectives | A reader may confuse the illustration with every DSGE | Reconstruct the model before method labels | Reviewed narrative choice |
| Smooth growth laboratory for perturbation | Standard SGU construction | The source household's binding boundary is nonsmooth and lacks the required interior center under its calibration | A second protagonist may break continuity | Explicitly state the changed law and return immediately | Teaching device only |
| Continuation parameter `lambda` | Rewrite decision | Keeps volatility `sigma` distinct from the perturbation path | Readers may mistake it for an estimated parameter | Define `lambda=0` and `lambda=1` before differentiation | Not a model change |
| Perturbation atlas | Synthesis across checked local-method papers | It directly addresses local coverage while preserving local derivatives | Teacher errors may be spread; no convergence theorem | Fresh residual, feasibility, conditioning, and held-out reference tests | Heuristic hypothesis only |

## Skeptical Preflight

The plan rejects the old outline as the default. Shorter length, fewer boxes, a
clean build, and source counts are not promotion criteria. The full rewrite is
provisional because the pilot has not received a human-reader verdict. No
solver, model, training, GPU, HMC, or default-policy execution is authorized.

## Execution And Verification

1. Write a new reader-facing TeX candidate; do not edit the frozen baseline.
2. Compile with `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
3. Render and inspect the complete PDF in page order.
4. Run citation, equation-label, and content-preservation checks.
5. Record author findings and leave the candidate human-reader pending.

## Stop Boundary

The candidate remains provisional until a prepared human reads it and reports
where the chain of inference breaks. A failed reader verdict triggers repairs
to the named locations; it does not authorize solver implementation.

## Execution Record

The new candidate is compiled and rendered at
`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_linear_narrative_survey_2026_07_31.pdf`.
It is 24 pages, has 38 of 38 protected-baseline citation families, and has no
unresolved citation, label, overfull-box, or underfull-box warnings. The full
author review is recorded at
`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/11_perturbation_extension/05_reviews/maliar_linear_narrative_full_rewrite_author_review_2026_07_31.md`.
The human-reader gate remains open.
