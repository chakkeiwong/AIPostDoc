# BGS D88 Staged Sampler Option Syntax And Bounded Protocol Debug Plan

Date: 2026-06-24

## Phase Objective

D88 executes the D87 handoff. The objective is to test whether source-backed
Dynare sampler/proposal alternatives can move the H2/H3 paper-zero candidates
past the D86 finite-but-broad-Rhat block, without turning a sampler diagnostic
into an unbounded posterior run or a model-choice claim.

The phase closes with exactly one of:

```text
D88_H2_H3_POSTERIOR_PROTOCOL_DIAGNOSTIC_PASS_WITH_NONCLAIMS
D88_FINITE_BUT_POSTERIOR_GEOMETRY_REMAINS_BLOCKED
D88_SAMPLER_OPTION_SYNTAX_BLOCKED
D88_RUNTIME_BLOCKED_WITH_EXACT_NEXT_NODES
```

This is not overall BGS project completion unless the final code and final doc
gates also pass in a later phase.

## Entry Conditions

| prerequisite | status |
| --- | --- |
| D85 replay/runtime repair | passed with `lyapunov_db` package-local driver patch |
| D86 H2/H3 finite posterior preflight | passed finite chain gate, failed convergence gate |
| D87 proposal-geometry audit | passed as a sampler/proposal protocol handoff |
| D88 protocol | `D88_REPAIRED_SAMPLER_PROPOSAL_PROTOCOL_READY_WITH_SYNTAX_PREFLIGHT` |
| final posterior/economic/model-choice readiness | blocked |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which bounded Dynare sampler/proposal protocol, if any, improves H2/H3 convergence diagnostics relative to D86F without crossing posterior-claim boundaries? |
| baseline | D86F H2/H3 MH4000, two-chain RWMH, `mh_jscale=0.15`, `mh_drop=0`, finite but raw and whitened Rhat blocked |
| primary pass criterion | Fresh finite H2 and H3 artifacts under a source-backed sampler family, with raw max split-Rhat `<=1.1`, no whitened eigendirection Rhat `>1.1`, finite draws/log posterior, and no degenerate acceptance/sticking |
| nomination criterion | Before any longer diagnostic, D88-B must improve raw max Rhat by at least 20 percent for both candidates versus D86F, or whitened max Rhat must fall below `1.2` for both candidates, with finite artifacts and no new broad offender class |
| diagnostics that can veto | parser failure; unsupported option syntax; nonfinite chains/log posterior; stale artifacts; return-code failure; acceptance/sticking degeneracy where acceptance is meaningful; worse broad Rhat; source/data/YAML/model edits; installed Dynare edits; unbounded MCMC; model choice from failed convergence |
| explanatory diagnostics | raw split-Rhat at full/drop25/drop50; whitened eigendirection split-Rhat; acceptance; finite counts; chain files; log-posterior range; leading raw offenders; leading whitened eigendirections; source/parser failure excerpts |
| nonclaims | no posterior validity, H2/H3 model choice, economic comparison, final code/doc, full 54-row model, pydsge-Dynare equivalence, shock extraction, counterfactual readiness, QE/CBL headline, or final BGS truth unless later gates pass |
| preserving artifacts | D88 plan, local runner, generated local `.mod`/data/mode copies, logs, JSON/TSV diagnostics, node cards, close record, gap ledger, senior-PI readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D86F MH4000 as comparator | D86 close and D87 protocol | newest finite H2/H3 posterior preflight baseline | a shorter D88 run can look better by noise only | require symmetric H2/H3, full/drop diagnostics, and nomination only, not promotion | reviewed baseline |
| H2/H3 definitions | D83-D86 source/code paper-zero repair | these are the source-backed paper-zero candidates currently under posterior comparison | paper-zero interpretation might still be incomplete | preserve nonclaims and do not alter equations in D88 | reviewed baseline |
| `lyapunov_db` driver patch | D85 repair | required to avoid Dynare smoother exit `-11` in this environment | could mask a different numerical issue | preserve driver patch and record backend in every row | reviewed default |
| `mh_replic=40` syntax probes | D87 protocol | enough to test parser/runtime artifact production without interpretation | tiny chains can be mistaken for evidence | Stage A records syntax only; no posterior interpretation | syntax-only |
| `mh_replic=1200`, `mh_nblocks=4` Stage B | D87 protocol | small but discriminating compared with D86B/D86C, enough to see if geometry improves | too short for final convergence | nomination only; D88-C required before posterior-readiness language | bounded diagnostic |
| source-informed preprocessor spellings | installed Dynare source and `strings /usr/bin/dynare-preprocessor` | local examples do not show sampler options, so syntax must be probed empirically | wrong spelling could falsely block a sampler family | try a bounded spelling set and preserve parser stderr | hypothesis |
| raw plus whitened diagnostics | D87 geometry result | D86 block persisted after whitening, so both diagnostics are needed | covariance whitening may not match non-RWMH proposal geometry exactly | use whitening as a comparator/veto, not as sole truth | reviewed diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D88 compares to D86F/D87, not earlier D82/D84 failed-mode states. |
| proxy metric promoted | PASS: syntax success, finite chains, acceptance, and partial Rhat improvement only nominate; they do not certify posterior validity. |
| missing stop conditions | PASS: close labels distinguish syntax block, finite-but-geometry-blocked, runtime block, and diagnostic pass. |
| unfair comparison | PASS: H2 and H3 use the same candidate definitions, data-window, mode files, backend patch, and diagnostics. |
| hidden assumptions | PASS: sampler spellings, chain length, whitening, and mode covariance are explicitly audited assumptions. |
| stale context | PASS: D88 creates fresh local artifacts and checks run-start timestamps before reading results. |
| artifacts would not answer question | PASS: Stage A answers parser/runtime support; Stage B answers whether sampler family improves the D86 geometry block; Stage C runs only if nominated. |

Plan verdict:

```text
D88_PLAN_AUDITED_AUTHORIZED_FOR_STAGED_SAMPLER_OPTION_DEBUG
```

## Repair Audit After Initial Syntax/Runtime Probe

The first D88 runner attempt exposed two material plan defects:

| defect | evidence | repair |
| --- | --- | --- |
| Syntax and runtime were coupled | several branches failed in the Dynare preprocessor before Octave runtime, while method-only TaRB parsed and then consumed a long timeout | add a preprocessor-only syntax substage before any Octave runtime |
| The option-list spelling was wrong | installed Dynare source expects `options_.posterior_sampler_options.sampling_opt`; the Dynare manual documents `posterior_sampler_options=(NAME, VALUE, ...)`, not a single quoted string assigned to `posterior_sampler_options` | test source/manual-backed option-list forms first, then run only parser-passing variants |
| TaRB runtime cost was underestimated | H2 method-only TaRB with only `mh_replic=40` timed out after a long bounded process-group run and wrote only a temporary chain file | classify TaRB as `D88_TARB_RUNTIME_COST_BLOCKED` after one confirmed timeout; do not run H3 TaRB or Stage B TaRB in the same pass |

Repaired plan verdict:

```text
D88_PLAN_REPAIRED_TO_SEPARATE_SYNTAX_FROM_RUNTIME_AND_CAP_TARB_COST
```

## Execution Ladder

1. Create package-local D88 runner and diagnostics.
2. Stage A0: for H2 and H3, run preprocessor-only syntax probes for:
   - method-only RWMH control;
   - RWMH Student proposal;
   - TaRB-MH random block proposal;
   - rotated slice;
   - independent MH Student proposal when source/manual syntax passes.
3. If the original D87 syntax fails, use the Dynare-manual syntax
   `posterior_sampler_options=(NAME, VALUE, ...)` and installed-source option
   names from `check_posterior_sampler_options.m`; do not treat a failed
   string-assignment spelling as family failure.
4. Stage A1: run bounded `mh_replic=40` runtime only for sampler variants that
   pass Stage A0 for both H2 and H3. If any TaRB H2/H3 method-only runtime has
   already timed out, skip further TaRB runtime in this pass and record
   `D88_TARB_RUNTIME_COST_BLOCKED`.
5. Stage B: for each non-TaRB family with H2 and H3 Stage-A1 runtime pass, run bounded
   `mh_replic=1200` diagnostics on H2/H3, using four blocks where supported.
6. Compute raw and whitened split-Rhat for full, drop25, and drop50; compute
   finite counts, chain counts, log-posterior range, acceptance where meaningful,
   and top offender/eigendirection summaries.
7. If a branch is nominated, Stage C may run one longer bounded diagnostic
   with four chains and `mh_replic=6000`, subject to the nomination criterion.
8. Write close record, node cards, gap ledger, senior-PI readout, and master
   program update.

## New Node Expansion Rule

D88 may continue without senior-PI interruption only when the new node:

- is package-local or read-only installed-source inspection;
- directly tests a source-backed sampler/proposal repair for the D86/D87 block;
- has bounded runtime and a recorded stop condition;
- records fresh-artifact checks and nonclaims;
- does not edit source YAML/data/model files or installed Dynare source.

## Forbidden Actions

- Editing source YAML, source data, source model files, or installed Dynare.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction, historical decomposition, or counterfactual runtime.
- H2/H3 model choice from failed or partial convergence diagnostics.
- Economic analysis before posterior diagnostics pass.
- Treating syntax probes, finite chains, or acceptance as posterior validity.

## Close Conditions

```text
D88_H2_H3_POSTERIOR_PROTOCOL_DIAGNOSTIC_PASS_WITH_NONCLAIMS
D88_FINITE_BUT_POSTERIOR_GEOMETRY_REMAINS_BLOCKED
D88_SAMPLER_OPTION_SYNTAX_BLOCKED
D88_RUNTIME_BLOCKED_WITH_EXACT_NEXT_NODES
```
