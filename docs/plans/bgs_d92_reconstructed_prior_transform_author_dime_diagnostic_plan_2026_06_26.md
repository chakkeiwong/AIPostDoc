# BGS D92 Reconstructed Prior-Transform Author-DIME Diagnostic Plan

Date: 2026-06-26

## Phase Objective

D92 follows the D91 result:

```text
D91_AUTHOR_STYLE_PYDSGE_DIME_MECHANICS_READY_FOR_BOUNDED_PROTOCOL
```

The objective is to test the closest remaining author-code sampler delta for the
D75-D restricted candidate: DIME in prior-transformed coordinates. The official
projectlib witness calls `use_prior_transform=True` and `bptrans`, but local
D38/D44/D59 evidence says the installed `bgs-pydsge-py38` package rejects that
native path. D92 therefore runs a package-local reconstructed transform wrapper
using installed `emcwrap.tools.get_prior` transform functions.

D92 is diagnostic only. It is not final BGS code/doc completion.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does a source-backed reconstructed prior-coordinate DIME diagnostic run cleanly for the D75-D restricted pydsge surface, and does it nominate a longer author-transform posterior protocol rather than blind Dynare RWMH lengthening? |
| baseline/comparator | D90 Dynare B2 failed posterior diagnostics; D91 raw-coordinate pydsge/DIME mechanics passed with finite HDF backend. |
| primary pass criterion | Package-local D92 runner loads the D91/D76 inputs, confirms native author `bptrans` is unavailable, constructs an explicit prior-coordinate transform from installed `emcwrap.tools.get_prior`, runs bounded DIME diagnostics with finite HDF chain/log-prob outputs, and writes transform-aware watched-parameter summaries. |
| diagnostics that can veto | source/local input mismatch, pydsge setup failure, transform round-trip failure, nonfinite transformed projected mode, all transformed-start log probabilities nonfinite, HDF backend unreadable, source/installed package edit, or treating the short diagnostic as convergence. |
| explanatory diagnostics | no-Jacobian versus Jacobian-adjusted transformed target behavior, finite log-probability counts, acceptance, raw/theta chain ranges, watched-parameter summaries, short-run split R-hat only as a smoke diagnostic. |
| not concluded | no posterior convergence, no posterior validity, no exact native author `bptrans` replication, no pydsge-Dynare equivalence, no full 54-row BGS model, no active `lamb_cbl` posterior, no shock extraction, no counterfactual readiness, no QE/CBL headline claim, no final BGS truth. |
| preserving artifacts | D92 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d92_reconstructed_prior_transform_author_dime_diagnostic_2026_06_26/` plus this plan and master-program row. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D75-D restricted candidate | D76/D90/D91 | current leading restricted matched pydsge/Dynare surface | fixed `lamb_cbl=0.149` overclaimed as full BGS | carry fixed-row nonclaim and 45-row count | reviewed baseline |
| D91 setup code reuse | D91 passed mechanics | avoids model/data drift while changing only sampler coordinate wrapper | inherited D91 bug contaminates D92 | reuse D91 local input hashes and setup gates | reviewed baseline |
| reconstructed prior transform | official script plus installed `emcwrap.tools.get_prior` | closest available local substitute for missing native `bptrans` | not exact author implementation | record native `bptrans` absence and label as reconstructed | hypothesis diagnostic |
| no-Jacobian target | possible compatibility approximation | tests sampler-coordinate mechanics closest to a naive internal transform wrapper | wrong target density | label diagnostic only; pair with Jacobian-adjusted target | explanatory |
| Jacobian-adjusted target | change-of-variables logic | tests mathematically adjusted transformed-coordinate posterior target | may not match old author implementation | label as transformed-coordinate diagnostic, not author oracle | explanatory |
| short DIME run | D91 mechanics ladder | detects transform/HDF/runtime viability before a long run | mistaken for convergence | explicit nonclaim and low-step gate | bounded diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D91 passing pydsge/DIME mechanics and D90 failed Dynare B2 posterior diagnostics. |
| proxy metric promoted | PASS: finite short DIME output only nominates a protocol; it cannot certify posterior validity. |
| hidden author-code assumption | PASS: D92 records native `use_prior_transform`/`bptrans` absence and labels the wrapper reconstructed. |
| unfair comparison | PASS: D92 compares coordinate/runtime viability, not posterior estimates against D90. |
| artifact-answer mismatch | PASS: D92 answers whether transformed-coordinate author-lane debugging is feasible, not whether the final BGS model is solved. |
| missing stop conditions | PASS: close as transformed-DIME viable, exact blocker, or final gate only if final gates actually pass. |

Audit verdict:

```text
D92_PLAN_AUDITED_RECONSTRUCTED_TRANSFORM_DIAGNOSTIC_ONLY
```

## Execution Ladder

1. Copy D91/D76 package-local inputs into the D92 package.
2. Reuse the D91 compatibility shims and model setup.
3. Record native `bptrans` / `use_prior_transform` availability status.
4. Construct prior-to-sampler and sampler-to-prior transforms from installed `emcwrap.tools.get_prior`.
5. Verify projected mode and finite starts in both raw and transformed coordinates.
6. Run bounded DIME diagnostics for no-Jacobian and Jacobian-adjusted transformed targets.
7. Write HDF summaries, watched-parameter summaries, and short-run smoke R-hat diagnostics.
8. If transformed DIME is viable, nominate D93 longer bounded author-transform posterior protocol.
9. If blocked, write exact blocker and nominate source-justified fallback.

## Allowed

- Package-local copies, scripts, HDF backends, logs, diagnostics, and reports.
- Bounded pydsge/emcwrap/emcee diagnostics in the existing py38 environment.
- Read-only inspection of installed package APIs and source/code witnesses.

## Forbidden

- Source YAML/data/model edits.
- Installed package edits.
- New package installation unless separately authorized.
- Unbounded posterior/MCMC.
- Shock extraction, historical decomposition, counterfactuals.
- Final BGS truth, posterior-validity, active `lamb_cbl`, full 54-row, or QE/CBL headline claims unless final gates pass.

## Close Conditions

```text
D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_DIAGNOSTIC_READY_WITH_LIMITS
D92_RECONSTRUCTED_PRIOR_TRANSFORM_DIME_BLOCKED_WITH_EXACT_REASON
D92_TRANSFORMED_DYNARE_FALLBACK_NOMINATED_WITH_SOURCE_COORDINATES
D92_FINAL_CODE_AND_DOC_GATE_PASS_WITH_RESTRICTED_NONCLAIMS
```

Unless the final-code and final-doc gates pass, D92 is a phase close only.
