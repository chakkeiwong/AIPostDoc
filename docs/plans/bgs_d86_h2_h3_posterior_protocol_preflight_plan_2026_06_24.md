# BGS D86 H2/H3 Posterior Protocol Preflight And Model-Choice Gate Plan

Date: 2026-06-24

## Phase Objective

D86 works backward from the final code/doc gates after D85 repaired replay and
bounded mechanics for the paper-zero CBL candidates. The endpoint is a
defensible H2-vs-H3 posterior/model-choice readiness state, or a
resolved-or-blocked report explaining exactly why readiness cannot yet be
reached.

This phase treats the D85 Dynare Lyapunov repair as a runtime portability guard,
not as a scientific claim. Longer posterior diagnostics may run only after fresh
H2/H3 no-MH replay preflight passes under the documented `lyapunov_db` backend.

## Entry Conditions

| prerequisite | status |
| --- | --- |
| D84 H2/H3 finite modes | passed; H2 `fval=1040.3984062147467`, H3 `fval=1040.67110328379`, both Hessian `2025/2025` and Cholesky pass |
| D85 replay save repair | passed; clean D76/H2/H3 replay writes standard binary MAT `results.mat` under `lyapunov_db` |
| D85I bounded mechanics | passed; H2/H3 `mh_replic=40`, one-chain mechanics writes fresh finite chain/log-kernel artifacts |
| posterior validity/convergence | not established; D85I short-chain modified harmonic mean output is `-Inf` |
| H2/H3 model choice | not established |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Are H2 and H3 ready for a fair posterior/model-choice comparison, after carrying forward the D85 runtime portability repair? |
| baseline/comparator | D85H clean no-MH replay and D85I bounded mechanics for H2/H3; D82 two-block MH400 preflight standard for split R-hat veto diagnostics |
| primary pass criterion | Fresh H2 and H3 no-MH replay pass under `lyapunov_db`, fresh bounded two-block MH preflight writes finite chain/result artifacts for both, split R-hat is computed for both with max `<=1.1`, and no veto diagnostic fires |
| readiness-with-limits criterion | Fresh replay and finite MH artifacts pass for both but split R-hat or other convergence diagnostics fail; D86 closes with exact posterior-readiness blocker and next tuning/lengthening nodes |
| veto diagnostics | source YAML/data/model edits; installed Dynare source edits; stale files counted as pass; unbounded posterior/MCMC; shock/counterfactual runtime; model choice based on 40-draw mechanics, log data density from too-short chains, or failed R-hat; hidden change to H2/H3 CBL definitions; missing runtime backend flags |
| explanatory diagnostics | Dynare/Octave version, backend flags, fresh file mtimes, parser/Dynare return codes, `M_.H` dimensions, CBL coefficients, chain finiteness, log-kernel finiteness, split R-hat, acceptance/history records, stdout/stderr warnings |
| what will not be concluded | no posterior validity if convergence vetoes fail; no final model selection; no economic comparison; no shock/counterfactual readiness; no full 54-row claim; no QE headline; no final BGS truth |
| preserving artifacts | D86 package, generated `.mod` files, runners, TSV/JSON summaries, node cards, result/close records, gap ledger, senior-PI readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| H2/H3 paper-zero definitions | D83-D86 source/code CBL algebra and D84 mode repair | candidates isolate paper-zero interpretations: H2 retains lagged CBL cashflow, H3 removes it | hidden generation bug changes the candidate definition | generated `.mod` CBL preflight and parameter inspection | reviewed default |
| `lyapunov_db` backend | D85F-G-H localized default crash and tested documented alternatives | documented Dynare backend; clean D85H replay and D85I mechanics pass | backend could mask a deeper numerical issue or change runtime behavior | fresh no-MH replay guard plus recorded backend flags | reviewed runtime guard |
| D82-style two-block MH400 preflight | D82 precedent | enough to compute split R-hat and expose gross convergence failure without unbounded MCMC | still too short for posterior inference; acceptance may be poor | chain finiteness and split R-hat veto; do not promote if failed | baseline diagnostic |
| `mh_jscale=0.05` | D63/D82 mechanics convention | known package-local setting that produced finite mechanics | may mix poorly and produce false readiness block | acceptance/history, R-hat, possible tuning node if finite but bad mixing | baseline diagnostic |
| `lik_init=2` for MH preflight | D85I mechanics used `lik_init=2`; D82 used `lik_init=1` | D85I demonstrated finite H2/H3 mechanics with the D85H replay artifacts | objective accounting may not compare exactly to D76/D82 | record initial log posterior; if comparison depends on likelihood level, add source-backed `lik_init=1` node | hypothesis |
| package-local variants only | master program and AGENTS.md | keeps source assets protected and audit reproducible | local copies may diverge silently | manifests and CBL/source inspection | required |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | D86 starts from D85H/D85I accepted artifacts, not the pre-D85 crashed replay state. |
| proxy metric promoted | Finite chains and short-chain log data density are not promotion criteria. Convergence vetoes dominate. |
| missing stop condition | Stop when readiness gates pass, all source-backed debug nodes hit genuine blockers, or the authorized time window elapses. |
| unfair comparison | H2 and H3 use the same data window, estimated dimensions, backend flags, MH budget, seed policy when available, and inspection code. |
| hidden assumptions | `lyapunov_db`, `mh_jscale`, and `lik_init` are recorded as defaults/hypotheses with diagnostics. |
| stale context | Fresh artifact mtime checks are mandatory after D85D exposed stale-file contamination. |
| artifact not answering question | Governance files do not count; runtime summaries must show fresh replay, fresh chains, finiteness, and convergence-veto status. |

Plan verdict:

```text
D86_PLAN_AUDITED_AUTHORIZED_FOR_POSTERIOR_PREFLIGHT
```

## Execution Ladder

1. Create D86 package and local source audit.
2. Run fresh no-MH replay preflight for H2 and H3 under `lyapunov_db` and binary MAT save behavior.
3. If replay passes, run bounded two-block MH400 preflight for H2 and H3 under the same backend.
4. Inspect chain files, history records, results files, CBL parameters, and split R-hat.
5. If finite artifacts pass but convergence vetoes fail, create source-backed debug nodes only when they directly affect H2/H3 posterior/model-choice readiness:
   - proposal scale/tuning node;
   - longer-but-bounded ladder node;
   - `lik_init` alignment node;
   - covariance/proposal source node.
6. Do not stop for small successes or single failures. Move to the next legitimate bounded node until readiness, exact blocker, or time close.
7. Write D86 phase result, gap ledger, senior-PI readout, and master-program update.

## New Debug Node Expansion Rule

A new D86 node may be expanded without senior-PI interruption only if all are
true:

- it is package-local;
- it is source/code/runtime-evidence backed;
- it directly affects H2/H3 posterior/model-choice readiness;
- it has a bounded diagnostic and explicit pass/fail criterion;
- it does not cross a forbidden boundary.

Each new node must have a short node card with hypothesis, evidence, diagnostic,
criterion, result, and nonclaims.

## D86B Proposal-Scale Ladder Addendum

The first D86 preflight passed fresh replay and finite two-block MH400 artifacts
for H2 and H3, but split R-hat failed badly (`H2 max > 4`, `H3 max > 5`) and
Dynare stdout reports very high current acceptance ratios, roughly 75-83 percent
by the end of the two chains. This is source-backed runtime evidence that the
proposal scale `mh_jscale=0.05` is likely too small for useful exploration.

| field | contract |
| --- | --- |
| engineering question | Does a bounded increase in proposal scale improve H2/H3 posterior preflight diagnostics without breaking finite-chain mechanics? |
| baseline/comparator | D86 `mh_jscale=0.05`, two-block MH400 for H2/H3: finite chains but split R-hat veto fails |
| candidates | `mh_jscale` values `0.15`, `0.25`, and `0.40`, using the same H2/H3 sources, `lyapunov_db`, `mh_replic=400`, `mh_nblocks=2`, and freshness checks |
| primary pass criterion | A common `mh_jscale` value for H2 and H3 writes finite chain/result artifacts, computes split R-hat, improves max R-hat materially versus `0.05`, and does not create runtime/nonfinite chain failure |
| readiness criterion | Same as D86: split R-hat max `<=1.1` for both candidates and no veto diagnostics |
| veto diagnostics | unbounded MCMC; treating improved-but-failed R-hat as posterior validity; choosing different scales for H2/H3 without a documented fairness rationale; source YAML/data/model edits |
| nonclaims | proposal-scale tuning is diagnostic only; no model choice, posterior validity, economic comparison, or final BGS truth follows from finite short chains |

D86B plan verdict:

```text
D86B_PLAN_AUDITED_AUTHORIZED_FOR_BOUNDED_PROPOSAL_SCALE_LADDER
```

## D86C Longer Bounded Chain Addendum

D86B found that all tested common proposal scales still produced finite chains
but failed split R-hat. The best common scale by max split R-hat was
`mh_jscale=0.15`: H2 max split R-hat `2.857773245127431`; H3 max split R-hat
`2.5946170423283084`. The acceptance ratios at this scale are no longer the
very-high `0.05` case, so the next legitimate debug node is a bounded length
test before changing model structure or priors.

| field | contract |
| --- | --- |
| engineering question | Is the D86B R-hat failure mainly a too-short-chain artifact at the best finite common proposal scale? |
| baseline/comparator | D86B `mh_jscale=0.15`, two-block MH400 for H2/H3: finite chains, H2 max R-hat `2.8578`, H3 max R-hat `2.5946` |
| candidates | Same H2/H3 package-local candidates with `mh_jscale=0.15`, `mh_replic=1200`, `mh_nblocks=2`, `mh_drop=0`, `lik_init=2`, `lyapunov_db` |
| primary pass criterion | Both H2 and H3 write fresh finite chain/result artifacts, split R-hat is computed, and max R-hat materially improves versus D86B `0.15` |
| readiness criterion | Same as D86: split R-hat max `<=1.1` for both candidates and no veto diagnostics |
| veto diagnostics | unbounded MCMC; source YAML/data/model edits; treating improved-but-failed R-hat as posterior validity/model choice; stale chain files; runtime timeout with no readable partial artifact |
| next-node rule if blocked | If finite but still R-hat blocked, inspect acceptance/history/proposal covariance geometry before any further lengthening or model claim. |
| nonclaims | longer bounded chains are diagnostic only; no posterior validity, model choice, economic comparison, shock/counterfactual readiness, or final BGS truth follows unless readiness gates pass |

D86C plan verdict:

```text
D86C_PLAN_AUDITED_AUTHORIZED_FOR_BOUNDED_LONGER_CHAIN_TEST
```

## D86D Chain Geometry And Offender Audit Addendum

D86C materially improved max split R-hat when the chain length rose from 400 to
1200 draws per block, but readiness still failed: H2 max split R-hat `2.2636`
with `36/45` parameters above `1.1`; H3 max split R-hat `1.9676` with `35/45`
parameters above `1.1`. The D86C next-node rule forbids blind further
lengthening before inspecting acceptance/history/proposal covariance geometry.

| field | contract |
| --- | --- |
| engineering question | Which parameters and chain/proposal diagnostics explain the remaining D86C convergence block, and is one more bounded longer rung justified? |
| baseline/comparator | D86B `mh_replic=400` at `mh_jscale=0.15` versus D86C `mh_replic=1200` at the same scale |
| diagnostic | Local read-only analysis of fresh D86B/D86C chain `.mat`, history `.mat`, and mode/proposal covariance artifacts |
| primary pass criterion | Produce parameter-level R-hat/offender table, acceptance counters, chain-mean gaps, proposal covariance conditioning, and a next-node verdict |
| veto diagnostics | editing source files; running new MCMC inside D86D; claiming posterior validity from local diagnostics; recommending further lengthening without material D86B-to-D86C improvement and no obvious geometry veto |
| nonclaims | D86D is explanatory only; it cannot establish posterior validity, model choice, economic comparison, or final BGS truth |

D86D plan verdict:

```text
D86D_PLAN_AUDITED_AUTHORIZED_FOR_READ_ONLY_CHAIN_GEOMETRY_AUDIT
```

## D86E Tail R-hat And Burn-in Sensitivity Addendum

D86B-D86C deliberately used `mh_drop=0` so startup behavior would not be
hidden. D86D then showed material D86B-to-D86C improvement, positive proposal
covariance, and acceptance around `0.42-0.48`. Before spending another bounded
MCMC rung, D86E checks whether the remaining R-hat block is dominated by early
chain transient behavior.

| field | contract |
| --- | --- |
| engineering question | Does predeclared tail-only split R-hat on existing D86B/D86C chains show that the convergence block is mostly startup transient rather than persistent poor mixing? |
| baseline/comparator | D86C full-chain split R-hat with `mh_drop=0`: H2 `2.2636`, H3 `1.9676`; D86B full-chain split R-hat at the same scale |
| diagnostic | Read-only tail R-hat at drop fractions `0.25`, `0.50`, and `0.75`, plus top offender comparison |
| primary pass criterion | Tail R-hat materially improves and either passes `<=1.1` at a predeclared drop fraction for both candidates or justifies one more bounded run with an explicit burn-in/drop rule |
| veto diagnostics | treating post-hoc tail R-hat as posterior validity; changing D86 readiness criteria without recording it; running new MCMC inside D86E; ignoring parameters whose tail R-hat remains high |
| nonclaims | D86E is a read-only diagnostic. It does not establish posterior validity, model choice, economic comparison, or final BGS truth. |

D86E plan verdict:

```text
D86E_PLAN_AUDITED_AUTHORIZED_FOR_READ_ONLY_TAIL_RHAT_AUDIT
```

## D86F Final Bounded Length-Discrimination Addendum

D86E rejected the hypothesis that the D86C R-hat block is merely a
burn-in-accounting artifact: tail-only R-hat remains worse than full-chain
R-hat. However, D86B-to-D86C full-chain R-hat improved materially, acceptance
is reasonable, and proposal covariance is positive definite. Therefore one
final bounded length-discrimination rung is justified before D86 closes as a
posterior-readiness blocker.

| field | contract |
| --- | --- |
| engineering question | Does a substantially longer but still bounded run at the validated common scale move H2/H3 from diagnostic finite chains to posterior-readiness, or does broad R-hat failure persist? |
| baseline/comparator | D86C `mh_replic=1200`, `mh_jscale=0.15`: H2 max R-hat `2.2636`, H3 max R-hat `1.9676`; D86E tail R-hat remains blocked |
| candidates | Same H2/H3 package-local candidates with `mh_jscale=0.15`, `mh_replic=4000`, `mh_nblocks=2`, `mh_drop=0`, `lik_init=2`, `lyapunov_db` |
| primary pass criterion | Both H2 and H3 write fresh finite chain/result artifacts, split R-hat is computed, and either readiness passes (`max <= 1.1`) or broad failure persists with exact offender table |
| stop rule | If D86F remains broadly blocked, close D86 with a posterior-readiness blocker and next source-backed nodes; do not chain another longer rung without a new proposal/geometry rationale. |
| veto diagnostics | source YAML/data/model edits; unbounded MCMC; treating failed R-hat as posterior validity/model choice; stale chain files; runtime timeout with no readable partial artifact |
| nonclaims | D86F is still a bounded diagnostic. No posterior validity, model choice, economic comparison, shock/counterfactual readiness, or final BGS truth follows unless readiness gates pass. |

D86F plan verdict:

```text
D86F_PLAN_AUDITED_AUTHORIZED_FOR_FINAL_BOUNDED_LENGTH_DISCRIMINATION
```

## D86G Final Offender Extraction Addendum

D86F hit the stop rule: finite fresh MH4000 chains exist for both candidates,
but broad split-R-hat failure persists. D86G is a read-only closeout extraction
so the phase result can name exact posterior-readiness blockers rather than
reporting only aggregate failure.

| field | contract |
| --- | --- |
| engineering question | Which parameter blocks remain the leading H2/H3 convergence blockers after the final bounded length-discrimination rung? |
| baseline/comparator | D86F MH4000 H2/H3 chains at `mh_jscale=0.15` |
| diagnostic | Local read-only parameter-level split-R-hat/offender table and acceptance/proposal summary for D86F artifacts |
| primary pass criterion | Produce exact top offenders, broad-failure counts, acceptance/proposal evidence, and next source-backed node recommendations for the D86 close record |
| veto diagnostics | running new MCMC; source YAML/data/model edits; treating offender extraction as posterior validity or model choice |
| nonclaims | D86G is closeout evidence only. It does not establish posterior validity, model choice, economic comparison, or final BGS truth. |

D86G plan verdict:

```text
D86G_PLAN_AUDITED_AUTHORIZED_FOR_READ_ONLY_FINAL_OFFENDER_EXTRACTION
```

## Forbidden Actions

- Editing source YAML, source data, or source model files.
- Editing installed Dynare source.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Final BGS truth claims unless final code/doc gates pass.
- Treating 40-draw mechanics or failed short-chain posterior output as convergence.
- Blind optimizer/model branching without source/code/runtime rationale.

## Close Conditions

```text
D86_H2_H3_POSTERIOR_MODEL_CHOICE_READINESS_PASS
D86_H2_H3_POSTERIOR_PREFLIGHT_FINITE_BUT_CONVERGENCE_BLOCKED
D86_H2_H3_POSTERIOR_PREFLIGHT_RUNTIME_BLOCKED
D86_REQUIRES_SENIOR_PI_INTERVENTION
```

If D86 closes without final code/doc gates, it is a phase close only, not
overall project completion.
