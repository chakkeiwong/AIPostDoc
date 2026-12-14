# BGS Pre-Runtime Parsed-Structure And Initval Contract Plan

Date: 2026-06-13

Objective:

```text
BGS_PRE_RUNTIME_PARSED_STRUCTURE_AND_INITVAL_CONTRACT_GATE
```

Master-program row:

```text
0.859AW
```

## Objective Classification

```text
MEETING_SCALE_OBJECTIVE_BLOCK_SUBSTEP
```

This is the safe linked frontier after the parser/preprocessor entry gate. It inspects the Dynare
parse artifact, evaluates parsed parameter assignments in declaration order, writes a mechanical
initval/shock policy, and prepares a narrow first-runtime authorization packet. It must not run
residuals, steady state, solver, simulation, estimation, likelihood, posterior, MCMC/HMC, or
empirical code.

## Evidence Contract

| field | value |
| --- | --- |
| question | After parser acceptance, what exact pre-runtime contract is needed before any honest first runtime/residual gate? |
| exact candidate artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod` |
| parse artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run/model/json/modfile.json` |
| baseline/comparator | Baseline is stopping after parser pass and asking the PI for the next microscopic permission. Comparator is jumping directly to `resid`, `steady`, `check`, or simulation without an evidence contract. |
| primary criterion | Produce a pre-runtime contract that resolves parsed structure, parameter finiteness, mechanical zero-init policy for the linear draft, shock policy, guard/branch carry-forward, first-runtime allowed command class, veto diagnostics, and non-claims. |
| veto diagnostics | Any actual Dynare/Octave runtime command; `resid`; `steady`; `check`; `stoch_simul`; solver; simulation; estimation; likelihood/posterior; MCMC/HMC; empirical code; YAML edit; branch truth claim; BGS correctness claim; executable/runtime readiness claim. |
| explanatory diagnostics | parsed equation inventory, lead/lag inventory, finite parameter assignment check, obvious denominator check, branch/guard carry-forward matrix. |
| artifact preserving result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_pre_runtime_parsed_structure_initval_contract_2026_06_13/` |
| not concluded | No residual validity, steady-state validity, solver validity, dynamic determinacy, OBC/ZLB validity, QE measurement validity, empirical replication, branch truth, BGS correctness, executable readiness, runtime readiness, thesis progress, product capability, or unsupervised-autonomy claim. |

## Default And Assumption Audit

| assumption | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| Dynare parse JSON is the right structure source | parser entry gate 0.859AV | reviewed input | hand-written inventories drift from actual parser | derive counts and rows from `modfile.json` |
| zero endogenous initvals are a reasonable first mechanical bridge for `model(linear)` | Dynare linear-model convention and current `.mod` block | hypothesis, not economic claim | zero residual behavior is misread as steady-state or correctness | label zero init as mechanical only and require separate runtime gate |
| parameter assignments can be evaluated before runtime | parsed `param_init` statements | reviewed precheck | divisions by zero or nonfinite values cause first runtime failure for mechanical reasons | evaluate assignment order and denominator watchlist before runtime |
| shocks can be initialized at zero for first deterministic residual check | DSGE diagnostic convention | hypothesis, not empirical claim | zero shocks are treated as data or model fit | state zero-shock policy as mechanical baseline only |
| branch/guard sidecars remain binding after parser pass | 0.859AR/0.859AV sidecars | reviewed constraint | parser pass silently promotes planning branch to truth | carry branch/guard matrix in runtime packet |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: starts from parser-accepted run copy and generated parse JSON. |
| proxy metrics | `PASS_WITH_LIMITS`: parameter finiteness and parse structure are only runtime-entry hygiene, not model validity. |
| missing stop condition | `PASS`: close must be authorization-ready-with-limits or named pre-runtime blocker. |
| unfair comparison | `PASS`: compares contract-building to premature runtime debugging. |
| hidden assumptions | `PASS_WITH_LIMITS`: zero init and zero shock policies are explicit hypotheses. |
| stale context | `PASS`: carries L64/L68/EQ8 branch vector and CBL/OBC/QE/YAML guards. |
| environment mismatch | `PASS`: no runtime environment is invoked. |
| artifact mismatch | `PASS`: outputs decide the next runtime authorization boundary. |

Audit verdict:

```text
PASS_TO_EXECUTE_BGS_PRE_RUNTIME_PARSED_STRUCTURE_AND_INITVAL_CONTRACT_GATE
```

## Required Artifacts

```text
runbook.md
parsed_structure_inventory.md
parameter_finiteness_precheck.md
initval_and_shock_policy.md
branch_guard_carry_forward_runtime_boundary.md
first_runtime_authorization_packet.md
local_review.md
senior_pi_readout.md
close_record.md
```

## Hard Stops

```text
NO_RESID
NO_STEADY
NO_CHECK
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT
NO_SOLVER
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_CODE
NO_YAML_EDIT
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```
