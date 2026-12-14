# BGS D93 Mode-Centered Transformed-DIME Diagnostic Plan

Date: 2026-06-26

## Phase Objective

D93 continues after the D92 phase close without treating D92 as overall BGS
completion. D92 proved that the reconstructed prior-transform DIME lane is
mechanically usable, but the tiny broad-prior-start smoke chains still showed
high split-Rhat across the financial/root block.

The D93 objective is to test the next source-backed debugging hypothesis:
whether transformed-coordinate DIME behaves materially better when initialized
near the projected D75-D/D91 mode rather than from broad finite prior draws.

This is still a diagnostic phase. It is not a final posterior protocol and not
final BGS code/doc completion.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are D92's high smoke diagnostics mainly a broad-start artifact, or does the D75-D restricted pydsge posterior remain locally hard even from mode-centered transformed-coordinate starts? |
| baseline/comparator | D92 reconstructed transformed-coordinate DIME from broad finite prior starts with finite HDF output but high smoke split-Rhat. |
| primary pass criterion | Package-local D93 runner reuses D91/D92 inputs, reconstructs the prior transform, verifies round-trip accuracy, builds finite mode-centered transformed starts, runs bounded DIME diagnostics, and records movement, finite log-probability, acceptance, watched-parameter summaries, and short smoke diagnostics. |
| diagnostics that can veto | source/local input mismatch, pydsge setup failure, transform round-trip failure, nonfinite projected mode, inability to construct finite mode-centered starts, unreadable HDF backend, zero movement/zero acceptance, source package edit, or any claim that the short diagnostic establishes posterior validity. |
| explanatory diagnostics | start-radius preflight, no-Jacobian versus Jacobian-adjusted target behavior, acceptance count, chain displacement from mode, raw-parameter ranges, watched-parameter summaries, and short-run split-Rhat only as a smoke diagnostic. |
| not concluded | no posterior convergence, no posterior validity, no exact native author `bptrans` replication, no pydsge-Dynare equivalence, no active `lamb_cbl` posterior, no full 54-row BGS model, no shock extraction, no counterfactual readiness, no QE/CBL headline replication, no final unique BGS truth. |
| preserving artifacts | D93 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d93_mode_centered_transformed_dime_diagnostic_2026_06_26/` plus this plan and master-program row. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D75-D restricted candidate | D75-D/D76/D90-D92 | current leading restricted matched pydsge/Dynare surface | fixed `lamb_cbl=0.149` overclaimed as full BGS | carry fixed-row and 45-row nonclaims | reviewed baseline |
| D91/D92 setup reuse | D91 and D92 passed mechanics | isolates start geometry from model/data drift | inherited setup bug contaminates D93 | copy hashes and rerun setup/round-trip gates | reviewed baseline |
| reconstructed transform | D92 `emcwrap.tools.get_prior` round-trip | closest local substitute for missing native author `bptrans` | not exact author implementation | record as reconstructed and non-authoritative | hypothesis diagnostic |
| mode-centered starts | D92 broad-start smoke failure | discriminates broad-start pathology from local posterior geometry | too local to reveal global mixing | label as local diagnostic, not convergence evidence | hypothesis diagnostic |
| no-Jacobian and Jacobian targets | D92 target variants | keeps compatibility and mathematical target distinctions visible | either target may be wrong for author parity | report both as diagnostics with nonclaims | explanatory |
| bounded DIME length | debugging ladder | enough to test movement/finiteness before expensive protocol | mistaken for posterior convergence | explicit close labels and no final gate | bounded diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D93 starts from D92's exact result and only changes start geometry. |
| proxy metric promoted | PASS: finite HDF, acceptance, and smoke Rhat only classify the next debugging node. They cannot certify posterior validity. |
| hidden author-code assumption | PASS: D93 inherits D92's explicit `bptrans` absence and reconstructed-transform label. |
| unfair comparison | PASS: D93 compares broad-start versus mode-centered diagnostic behavior, not final posterior estimates. |
| artifact-answer mismatch | PASS: D93 answers whether a longer transformed posterior protocol is plausible or whether local geometry remains blocked. |
| missing stop conditions | PASS: close as transformed local diagnostic ready, local geometry still blocked, exact runtime blocker, or final gate only if final gates actually pass. |

Audit verdict:

```text
D93_PLAN_AUDITED_MODE_CENTERED_TRANSFORMED_DIME_DIAGNOSTIC_ONLY
```

## Execution Ladder

1. Copy D92/D91-compatible inputs into the D93 package.
2. Reuse D91 compatibility shims and pydsge setup without source edits.
3. Reconstruct the prior transform using installed `emcwrap.tools.get_prior`.
4. Verify projected mode, transform round-trip, and finite target values.
5. Run a small mode-centered start-radius preflight in transformed coordinates.
6. Run bounded DIME diagnostics from finite mode-centered starts.
7. Write HDF, movement, watched-parameter, and smoke-Rhat summaries.
8. If mode-centered transformed chains move and remain finite, nominate a longer transformed posterior protocol with explicit convergence budget.
9. If they remain high-Rhat/stuck even locally, nominate source/model geometry repair rather than another blind length rung.

## Allowed

- Package-local copies, scripts, HDF backends, logs, diagnostics, node cards, and close records.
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
D93_MODE_CENTERED_TRANSFORMED_DIME_DIAGNOSTIC_READY_WITH_LIMITS
D93_LOCAL_TRANSFORMED_GEOMETRY_STILL_BLOCKED_WITH_EVIDENCE
D93_MODE_CENTERED_TRANSFORMED_DIME_BLOCKED_WITH_EXACT_REASON
D93_FINAL_CODE_AND_DOC_GATE_PASS_WITH_RESTRICTED_NONCLAIMS
```

Unless the final-code and final-doc gates pass, D93 is a phase close only.
