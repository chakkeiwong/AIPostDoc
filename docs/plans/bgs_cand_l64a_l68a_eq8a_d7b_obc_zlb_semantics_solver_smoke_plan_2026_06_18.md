# BGS Candidate D7b OBC/ZLB Semantics And Solver-Smoke Boundary Plan

Date: 2026-06-18

Master-program row: `0.859CU`

## Objective

Continue the Decision-2 debug ladder for planning-leading candidate
`cand_l64a_l68a_eq8a` by auditing the D7 OBC/ZLB adapter semantics before any solver run.

This plan decides whether the D7 adapter's lower-bound object, units, bind/relax inequalities,
and next solver surface are coherent enough to justify a separate D8 solver-smoke plan.

## Scientific Question

Does the D7 Dynare OccBin-style adapter encode the same lower-bound semantics as the BGS
paper/YAML/pydsge witness?

In particular:

```text
r = max(x_bar, rn)
slack/interior: rn >= x_bar and r = rn
binding:        rn <  x_bar and r = x_bar
```

where `r` is the actual constrained policy-rate deviation, `rn` is the notional Taylor-rule
deviation, and `x_bar` is the lower-bound threshold in the same deviation units as `r`.

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D7 isolated adapter | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_2026_06_18/run/cand_l64a_l68a_eq8a_d7_obc_adapter.mod` |
| BGS YAML witness | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` |
| pydsge constraint witness | `docs/FullRealLifeCaseStudy/00_sources/external_docs/pydsge_modules.html` |
| C.80/OBC proposition packet | `docs/FullRealLifeCaseStudy/03_research_dossiers/policy_qe_obc_c80/proposition_packet.md` |
| typed OBC fixture | `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/nodes/ON-OBC-01_typed_obc_runtime_fixture.md` |
| BGS derivation chapter | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex` |
| Dynare OccBin syntax witness | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7b_obc_zlb_semantics_solver_smoke_plan_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
d7b_bound_unit_audit.md
d7b_bind_relax_semantics_audit.md
d7b_solver_surface_decision.md
d7b_local_check_record.md
d7b_close_record.md
d7b_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair |
| --- | --- | --- |
| wrong baseline | PASS | reads the D7 isolated adapter and original BGS YAML/source witnesses, not stale branch notes |
| proxy metric promoted | PASS WITH GUARD | parser success from D7 is only syntax evidence; D7b requires unit and inequality semantics |
| missing stop condition | PASS | stop after semantic audit unless a separate D8 solver-smoke plan is created |
| unfair comparison | PASS WITH GUARD | all eight finite candidates remain retained; D7b only audits the planning-leading debug target |
| hidden solver claim | PASS WITH HARD GUARD | no `occbin_solver`, pydsge, simulation, likelihood, posterior, or estimation in D7b |
| hidden branch collapse | PASS WITH HARD GUARD | `L64-B`, `L68-B`, `EQ8-B`, and `L64-C` remain live boundaries |
| command artifact would not answer question | PASS | numerical bound check and source/adapter scans directly answer the D7b question |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D7B_SEMANTIC_GATE_NO_SOLVER
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| `r` is constrained actual rate deviation | YAML `constrained: [r]`; D7 adapter comments | reviewed default | `r`/`rn` reversed | source line and adapter scan |
| `rn` is notional Taylor-rule deviation | YAML policy row; local OBC dossier | reviewed default | bind/relax uses realized rather than notional selector | compare to max-rule dossier and pydsge witness |
| `x_bar` is in deviation units | YAML FFR measurement row and `x_bar` formula | hypothesis to audit | using zero instead of shifted threshold | compute `conster`, `elb_level`, and `x_bar` |
| bind when `rn < x_bar` | max-rule semantics and Dynare OccBin convention | hypothesis to audit | inequality direction reversed | truth-table and source comparison |
| binding row `r = x_bar` | max-rule semantics | hypothesis to audit | binding row should be `r = 0` in another normalization | unit audit against FFR measurement equation |
| next runtime surface | D7 adapter is Dynare OccBin syntax; pydsge source is original YAML semantics | decision after audit | testing wrong implementation surface | solver-surface decision note |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are the D7 adapter's lower-bound value, bind/relax inequalities, and runtime-surface choice semantically coherent enough to justify a D8 solver smoke? |
| primary criterion | source/YAML/pydsge witnesses agree that `r=max(x_bar,rn)` with `r` constrained, `rn` notional, `x_bar=elb_level-conster`, adapter has `r=rn` under relax, `r=x_bar` under bind, and `bind rn < x_bar; relax rn >= x_bar` |
| veto diagnostics | `x_bar` inconsistent with FFR measurement row; inequality direction reversed; adapter uses `r` instead of `rn` as bind selector without justification; active solver/simulation commands in D7b; source/YAML edit; candidate-family pruning; branch-truth claim |
| explanatory diagnostics | numeric bound table; source line anchors; proposition-packet truth table; Dynare OccBin syntax comparison; pydsge placeholder comparison |
| non-conclusions | no OBC/ZLB solution, no policy IRF, no stochastic/perfect-foresight simulation, no pydsge validation, no likelihood/posterior, no branch truth, no BGS correctness, no executable/runtime readiness |
| artifact | D7b output package |

## Forbidden Actions

```text
NO_OCCBIN_SOLVER_IN_D7B
NO_PYDSGE_RUN_IN_D7B
NO_OBC_POLICY_SIMULATION_IN_D7B
NO_STOCH_SIMUL_IN_D7B
NO_PERFECT_FORESIGHT_SOLVER_IN_D7B
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_L64C_AUTHORING
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

## Execution Steps

1. Record the D7 adapter, YAML, pydsge, proposition-packet, and OccBin syntax witnesses.
2. Compute `gamma`, `PI`, `beta`, `RN`, `conster`, `elb_level`, and `x_bar` from the YAML calibration.
3. Verify that `FFR = conster + r` implies `r = x_bar` gives `FFR = elb_level`.
4. Compare adapter rows to max-rule semantics: slack when `rn >= x_bar`; bind when `rn < x_bar`.
5. Compare Dynare OccBin syntax witness and pydsge placeholder witness.
6. Decide whether D8 should use Dynare OccBin first, pydsge first, or stop.
7. Write local checks, senior-PI readout, close record, and next boundary.
8. Update master row `0.859CU`.
