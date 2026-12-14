# BGS D94 Longer Mode-Centered Jacobian Transformed-DIME Preflight Plan

Date: 2026-06-26

## Phase Objective

D94 follows D93:

```text
D93_LOCAL_TRANSFORMED_GEOMETRY_STILL_BLOCKED_WITH_EVIDENCE
```

D93 showed that reconstructed transformed-coordinate DIME is finite and moving
from mode-centered starts, and that the medium-radius Jacobian branch is the
best local diagnostic among the tested variants. D94 runs the next bounded
single-target preflight: a longer medium-radius, Jacobian-adjusted,
mode-centered transformed-DIME diagnostic with more walkers and more steps.

D94 is still preflight. It does not authorize shock extraction, economic
analysis, counterfactuals, or final BGS truth claims.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the best D93 branch continue improving under a longer bounded transformed-coordinate DIME preflight, or does the local posterior geometry remain blocked even after the broad-start artifact is removed? |
| baseline/comparator | D93 medium-radius Jacobian branch: 48 walkers, 64 steps, finite/moving, max smoke R-hat `1.6377`, `45/45` above `1.1`. |
| primary pass criterion | Package-local D94 runner reuses D93/D92 inputs, reconstructs the transform, initializes finite mode-centered starts at radius `0.08`, runs one bounded Jacobian-adjusted DIME chain with 128 walkers and 256 steps, and writes HDF/movement/R-hat summaries. |
| diagnostics that can veto | setup failure, transform round-trip failure, nonfinite starts, unreadable HDF, nonfinite log probabilities, zero movement/zero acceptance, worse local smoke than D93 without explanation, package/source edits, or posterior-validity overclaim. |
| explanatory diagnostics | acceptance/movement, local covariance eigenspectrum, R-hat trend versus D93, watched-parameter ranges, top blocked parameters, and effective local displacement from the projected mode. |
| not concluded | no posterior convergence unless diagnostics actually pass; no final posterior validity; no exact native author `bptrans`; no full 54-row BGS; no active `lamb_cbl`; no shock/counterfactual/economic analysis; no final BGS truth. |
| preserving artifacts | D94 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26/` plus this plan and master-program row. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D75-D restricted candidate | D75-D/D76/D90-D93 | current leading restricted matched pydsge/Dynare surface | overclaimed as full BGS | carry fixed-row and 45-row nonclaims | reviewed baseline |
| reconstructed transform | D92/D93 | only available local substitute for missing native `bptrans` | not exact author parity | record native absence and transform hash/round-trip | hypothesis diagnostic |
| medium radius `0.08` | D93 best smoke max R-hat | gives broader local cloud than tight starts while remaining finite | too broad or too narrow | compare start log-prob and displacement to D93 | reviewed hypothesis |
| Jacobian-adjusted target | D92/D93 | mathematically coherent transformed-coordinate density | may not match historical author implementation | keep no-author-parity nonclaim | reviewed hypothesis |
| 128 walkers, 256 steps | bounded escalation from D93 | closer to author-style ensemble behavior while staying finite and reviewable | still too short for final posterior | declare preflight only; no posterior validity unless gate passes | bounded diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D94 directly compares against D93's best branch. |
| proxy metric promoted | PASS: R-hat/movement are preflight diagnostics unless they satisfy the declared posterior gate in a later protocol. |
| hidden author assumption | PASS: native `bptrans` remains absent; D94 is reconstructed-transform only. |
| blind lengthening | PASS: D94 is not a blind Dynare ladder; it follows a diagnosed D93 branch and changes one bounded dimension set. |
| unfair comparison | PASS: D94 asks whether longer local transformed DIME improves from D93, not whether BGS is solved. |
| missing stop conditions | PASS: close as preflight ready, still blocked, exact runtime blocker, or final gate only if final gates actually pass. |

Audit verdict:

```text
D94_PLAN_AUDITED_LONGER_MODE_CENTERED_JACOBIAN_TRANSFORMED_DIME_PREFLIGHT_ONLY
```

## Execution Ladder

1. Copy D93/D92-compatible local inputs into the D94 package.
2. Reuse D91 compatibility shims and pydsge setup.
3. Reconstruct the prior transform and verify projected-mode round trip.
4. Build 128 finite transformed starts at radius `0.08`.
5. Run 256 DIME steps with the Jacobian-adjusted target.
6. Write HDF, movement, covariance, watched-parameter, and smoke-Rhat summaries.
7. If local diagnostics improve enough, nominate a true posterior protocol with stricter convergence and budget.
8. If diagnostics remain blocked, nominate source/model geometry repair or an exact author-transform parity search, not another blind length rung.

## Allowed

- Package-local copies, scripts, HDF backends, logs, diagnostics, node cards, close records.
- Bounded pydsge/emcwrap/emcee diagnostics in the existing py38 environment.
- Read-only source/package inspection if needed.

## Forbidden

- Source YAML/data/model edits.
- Installed package edits.
- New package installation unless separately authorized.
- Unbounded posterior/MCMC.
- Shock extraction, historical decomposition, counterfactuals, economic analysis.
- Final BGS truth, posterior validity, active `lamb_cbl`, full 54-row, or QE/CBL headline claims unless final gates pass.

## Close Conditions

```text
D94_LONGER_TRANSFORMED_DIME_PREFLIGHT_IMPROVES_AND_POSTERIOR_PROTOCOL_NOMINATED
D94_LONGER_TRANSFORMED_DIME_GEOMETRY_STILL_BLOCKED_WITH_EVIDENCE
D94_LONGER_TRANSFORMED_DIME_RUNTIME_BLOCKED_WITH_EXACT_REASON
D94_FINAL_CODE_AND_DOC_GATE_PASS_WITH_RESTRICTED_NONCLAIMS
```

Unless the final-code and final-doc gates pass, D94 is a phase close only.
