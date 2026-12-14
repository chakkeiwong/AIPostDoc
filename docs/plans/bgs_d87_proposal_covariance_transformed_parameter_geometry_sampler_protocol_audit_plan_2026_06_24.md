# BGS D87 Proposal Covariance, Transformed-Parameter Geometry, And Sampler Protocol Audit Plan

Date: 2026-06-24

## Phase Objective

D87 works backward from the D86 close state: H2 and H3 paper-zero candidates
produce fresh finite Dynare MH chains, but broad split-R-hat failure persists
after a bounded proposal-scale ladder and MH4000 final rung. The objective is
not to run another blind longer chain. The objective is to diagnose whether the
D86 convergence failure is explained by proposal covariance geometry,
transformed/raw parameter-space mismatch, chain starting policy, parameter
blocking, or a source-supported sampler protocol issue, and then produce either:

```text
D88_REPAIRED_SAMPLER_PROPOSAL_PROTOCOL_READY
```

or a resolved D87 blocker report with exact remaining source-backed nodes.

This is a phase close only. It cannot certify posterior validity, H2/H3 model
choice, economic comparison, shock/counterfactual readiness, final code/doc
gates, or final BGS truth.

## Entry Conditions

| prerequisite | status |
| --- | --- |
| D85 runtime replay repair | passed with documented `lyapunov_db` backend and clean `results.mat` writes |
| D86 finite-chain gate | passed for H2 and H3; MH4000 chains have finite `x2` and finite `logpo2` |
| D86 convergence gate | failed; H2 max split R-hat `1.8773`, H3 max split R-hat `1.8769` |
| D86 burn-in/tail hypothesis | rejected; D86E tail-only R-hat worsened rather than fixed the block |
| D86 top offenders | H2: `rho_lk`, `theta`, `LEV`, `e_z`, `kap_tau`, `rho_r`; H3: `phi_pi`, `theta`, `rho_u`, `mean_l`, `phi_y`, `e_i` |
| posterior/model-choice readiness | blocked |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Why do D86 H2/H3 finite Dynare MH chains fail broad split-Rhat, and what source-backed sampler/proposal repair, if any, should govern D88? |
| exact baseline/comparator | D86F MH4000 H2/H3 chains at common `mh_jscale=0.15`, `mh_nblocks=2`, `mh_drop=0`, finite mode covariance `hh`, and D86G offender table |
| primary pass criterion | A D87 report identifies a concrete, source/code/runtime-supported reason for the convergence block and specifies a bounded D88 sampler/proposal protocol whose settings, diagnostics, pass/fail gates, and nonclaims are explicit |
| blocker criterion | If diagnostics show no justified repair, or all repairs cross forbidden boundaries, close with exact unresolved blockers and next legitimate evidence nodes |
| diagnostics that can veto | source YAML/data/model edits; installed Dynare edits; unbounded MCMC; new chain lengthening without a proposal/source rationale; treating failed R-hat or finite chains as posterior validity; unsupported sampler switches; stale D86 artifacts; D88 protocol without an explicit convergence gate |
| explanatory diagnostics | proposal covariance eigenvalues/condition; offender loading on covariance eigenvectors; split-chain mean gaps in raw and whitened coordinates; chain start separation; prior/bounds/proposal status of offenders; Dynare source behavior for initialization, proposal covariance, blocking, `mh_jscale`, `mh_init_scale`, and available sampler options |
| what will not be concluded | no posterior convergence, no model selection, no economic comparison, no final code/doc, no full 54-row model, no pydsge-Dynare equivalence, no shock extraction, no counterfactual readiness, no QE headline, no unique BGS truth |
| preserving artifacts | D87 plan, package, read-only diagnostic scripts, TSV/JSON summaries, node cards, source audit notes, D87 phase close report, D88 protocol or blocker report, gap ledger, senior-PI readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D86F MH4000 as baseline | D86 close record | newest finite bounded posterior preflight evidence | might overfocus on long-chain artifacts and miss earlier scale evidence | compare D86B-D86F summaries where needed | reviewed baseline |
| raw Dynare parameter chain `x2` | Dynare chain artifact | split R-hat was computed on these estimated-parameter coordinates | transformed/bounded internal geometry may not be visible in raw coordinates | inspect priors/bounds and covariance eigenvectors | baseline diagnostic |
| mode covariance `hh` as proposal covariance source | D86 generated mode files and Dynare convention | D86 used mode-file/covariance-based proposal; geometry must be audited before more MH | covariance may be a poor local approximation in weak-ID/non-Gaussian regions | eigenvalue/loadings/whitened split-mean diagnostics | hypothesis |
| Dynare RWMH source as sampler authority | installed Dynare source used by D86 | local runtime behavior should be explained by the code that ran | installed source is implementation evidence, not a statistical oracle | inspect only relevant files and record exact implications | source/code evidence |
| no new MCMC before source-backed protocol | D86 stop rule and user prompt | prevents blind lengthening and governance-only drift | overconservative if a tiny targeted probe is needed | allow only after D87 identifies source-backed diagnostic protocol | required |
| package-local scripts only | AGENTS and master program | protects source assets and reproducibility | local package may miss installed-source behavior | source-path audit plus package manifests | required |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D87 starts from D86F/D86G finite-but-blocked evidence, not older failed mode or replay states. |
| proxy metric promoted | PASS: finite chains, acceptance, and improved R-hat are explanatory only unless the D88 convergence gate passes. |
| missing stop conditions | PASS: stop with D88 protocol only if diagnostics support it; otherwise close as blocker; do not chain blind MCMC. |
| unfair comparison | PASS: H2 and H3 are audited symmetrically against the same sampler/proposal questions. |
| hidden assumptions | PASS: proposal covariance, raw coordinate diagnostics, and Dynare-source authority are explicitly hypotheses or evidence classes. |
| stale context | PASS: D87 reads named D86 final artifacts and records their paths; no stale generated output is promoted without file existence checks. |
| artifacts would not answer question | PASS: geometry/source diagnostics directly test the D86 stop-rule hypotheses and produce an actionable D88 protocol or a blocker. |

Plan verdict:

```text
D87_PLAN_AUDITED_AUTHORIZED_FOR_READ_ONLY_GEOMETRY_AND_SAMPLER_PROTOCOL_AUDIT
```

## Execution Ladder

1. Create the D87 package and preserve the D86 entry evidence.
2. Run a read-only proposal/chain geometry audit:
   - raw split-Rhat/offender confirmation;
   - mode covariance eigenvalue/condition summary;
   - split-chain mean gaps projected into proposal eigenvectors;
   - whitened split-chain gaps under the mode covariance;
   - offender loadings on leading weak/strong covariance directions;
   - starting-point separation and final-chain separation diagnostics.
3. Inspect `estimated_params` blocks in the H2/H3 final `.mod` files for prior family, prior mean, standard deviation, and bounds of D86G offenders.
4. Inspect installed Dynare source files for:
   - whether each MH block starts from perturbed mode or previous MCMC state;
   - proposal covariance and `mh_jscale` behavior;
   - `mh_init_scale` behavior;
   - available sampler/proposal options including RWMH, TaRB-MH, independent MH, and slice;
   - parameter-blocking behavior.
5. Compare D87 findings against closest local protocol artifacts: D82, D86, and D77 posterior-preflight notes.
6. If a source-backed repair exists, write `d88_repaired_sampler_proposal_protocol.md` with exact settings, gates, and nonclaims.
7. Otherwise write a D87 blocker report with precise unresolved paths.
8. Update D87 gap ledger, senior-PI readout, and the master program.

## New Node Expansion Rule

A D87 node may be expanded without stopping for senior-PI intervention only if
all are true:

- it is package-local or read-only installed-source inspection;
- it directly explains D86 broad R-hat failure or supports a D88 repair;
- it has an explicit evidence contract and stop criterion;
- it does not run unbounded MCMC or edit protected sources;
- it records nonclaims.

## Forbidden Actions

- Editing source YAML, source data, or source model files.
- Editing installed Dynare source.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Final BGS truth claims unless final code/doc gates pass.
- Treating finite chains, acceptable acceptance rates, or partial R-hat improvement as posterior validity.
- Running another blind length rung before a source/code/runtime-supported D88 protocol exists.

## Close Conditions

```text
D88_REPAIRED_SAMPLER_PROPOSAL_PROTOCOL_READY
D87_PROPOSAL_GEOMETRY_SOURCE_AUDIT_BLOCKED_NO_JUSTIFIED_REPAIR
D87_REQUIRES_SENIOR_PI_INTERVENTION
```

If D87 closes without final code/doc gates, it is a phase close only, not
overall project completion.
