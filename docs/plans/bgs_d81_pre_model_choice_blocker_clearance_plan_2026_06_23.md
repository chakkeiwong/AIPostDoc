# BGS D81 Pre-Model-Choice Blocker Clearance Plan

Date: 2026-06-23

Parent phase: D80 active `lamb_cbl` rank-aware classification and D75-D Option
B protocol.

## Objective

Run a bounded six-hour-style blocker-clearance phase before deciding between
`lambda_CBL=0` and `lambda_CBL=0.149`.

D81 does **not** choose the final liquidity-effect model. It clears the
evidence and tooling blockers that must be clean before the later two-candidate
posterior/economic comparison:

1. audit the eight non-`lamb_cbl` fixed/deferred rows in D75-D;
2. prepare posterior-convergence diagnostics and run only authorized bounded
   diagnostics;
3. tighten pydsge-Dynare objective residual accounting;
4. fix or quarantine the D80 profile replay `-11` issue;
5. define shock/counterfactual readiness gates;
6. refresh the senior-PI-readable report/ledger with these decisions.

## Entry Conditions

| condition | status |
| --- | --- |
| D75-D leading restricted candidate exists | satisfied |
| D75-D finite/PD Dynare mode/covariance exists | satisfied |
| D76 restricted pydsge mapping exists | satisfied |
| D77 MH200 mechanics/readiness exists | satisfied |
| D80 active `lamb_cbl` nonfinite-surface classification exists | satisfied |
| User decision on `lambda_CBL=0` vs `0.149` | explicitly deferred |
| Unbounded posterior/MCMC | not authorized |
| Shock/counterfactual extraction | not authorized |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the current D75-D infrastructure be made clean enough to support a later fair two-candidate comparison between `lambda_CBL=0` and `lambda_CBL=0.149`? |
| exact baseline/comparator | D75-D/D76/D77/D80; D75-D active rows `phi_y`, `LEV`, `pac`, `theta`; fixed/deferred rows `lamb_cbl`, `mean_spread`, `mean_term_spread`, `rho_g`, `rho_gz`, `rho_i`, `rho_w`, `rho_z`, `zeta_w` |
| primary criterion | A blocker-clearance package classifies each of blockers 2-6 as closed, narrowed, quarantined, or still blocking with exact next action; no model-choice claim is made |
| diagnostics that can veto | Any unexamined non-`lamb_cbl` fixed row whose provenance is unknown; posterior diagnostic scripts that cannot read Dynare chain files; objective residual accounting that drifts outside the D76/D73 explanation band without explanation; a profile replay fix that edits source model/data/YAML; shock/counterfactual gates that omit posterior prerequisites |
| explanatory diagnostics | Row provenance matrix, source/code references, D76 objective residual decomposition, D80 profile log inspection, chain-file parser smoke tests, shock/counterfactual target checklist |
| what will not be concluded | No choice between `lambda_CBL=0` and `0.149`; no full 54-row BGS truth; no posterior convergence unless a declared chain protocol actually passes; no shock/counterfactual readiness; no QE/CBL headline replication |
| preserving artifact | D81 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d81_pre_model_choice_blocker_clearance_2026_06_23/` plus this plan |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| defer `lambda_CBL` model choice | user direction on 2026-06-23 | fair comparison needs clean posterior/economic infrastructure first | D81 might accidentally promote `0.149` because D75-D currently uses it | all D81 reports label both `0` and `0.149` as future candidates | reviewed boundary |
| use D75-D infrastructure as baseline | D75-D/D76/D77/D80 | best current runnable/mapped restricted surface | hides that `lambda_CBL=0` may require a new copied variant | D81 produces future-variant requirements, not final choice | reviewed baseline |
| keep package-local edits only | AGENTS and BGS protocols | avoids corrupting source evidence | accidental source YAML/model edits | local artifact manifest and git status checks | reviewed boundary |
| treat `-11` profile exits as engineering issue | D80 | logs printed useful values but no durable result files | overreliance on partial runs | classify as fixed only if replay writes expected artifacts and exits 0 | hypothesis |
| posterior diagnostics before posterior interpretation | scientific policy | MH200 mechanics is not convergence | false posterior claim from short chain | scripts must distinguish finite mechanics, acceptance, R-hat/ESS, trace checks | reviewed default |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D81 starts from D75-D/D76/D77/D80 and explicitly defers `lambda_CBL` choice |
| proxy metrics treated as promotion criteria | PASS_WITH_LIMIT: MH mechanics, profile logs, and residual accounting can only clear infrastructure blockers |
| missing stop conditions | PASS: stop with blocker-clearance report, exact remaining blockers, or genuine senior-PI intervention point |
| unfair comparison | PASS: no comparison between `0` and `0.149` is made until both have equivalent posterior/economic treatment |
| hidden assumptions | PASS_WITH_RISK: eight fixed rows may be legitimate calibrations or hidden bugs; D81 must classify row by row |
| stale context | PASS: D81 must cite D76/D77/D80 current evidence, not stale D63/D64-only conclusions |
| artifacts would not answer question | PASS: row audit, profile quarantine/fix, objective accounting, posterior diagnostic scripts, and readiness gate directly support the later comparison |

Verdict:

```text
PASS_TO_EXECUTE_D81_PRE_MODEL_CHOICE_BLOCKER_CLEARANCE
```

## Execution Ladder

1. Create D81 package scaffolding and artifact manifest.
2. Build an eight-row fixed/deferred audit with source/code/runtime provenance.
3. Inspect D80 `-11` profile logs/scripts and either run a bounded package-local
   fix or quarantine the issue with exact cause and nonclaim.
4. Recheck D76 objective residual accounting and preserve a compact residual
   certificate for later posterior/economic comparison.
5. Create posterior diagnostic scripts/manifests that can read Dynare chain
   files and compute finite/acceptance/basic split-chain diagnostics when real
   chains exist. Run only smoke tests on existing D77 MH200 artifacts unless
   separately authorized.
6. Define shock/counterfactual readiness gates: posterior prerequisites, target
   figures/variables, shock definitions, comparison metrics, and nonclaims.
7. Write D81 gap ledger, phase result, senior-PI readout, and report refresh.
8. Patch the master program with the D81 result and next frontier:
   `D82_TWO_CANDIDATE_LAMBDA_CBL_POSTERIOR_AND_ECONOMIC_COMPARISON`.

## Allowed

- Package-local copies, scripts, diagnostics, and documentation.
- Bounded Dynare/pydsge diagnostics needed to fix/quarantine D80 profile replay
  or inspect existing chain artifacts.
- Read-only source/code inspection.
- Claude read-only review if a material ambiguity remains.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Choosing between `lambda_CBL=0` and `lambda_CBL=0.149`.
- Final BGS truth, full 54-row, posterior convergence, QE headline, or
  shock/counterfactual readiness claims unless their explicit future gates pass.

## Close Conditions

Close with one of:

```text
D81_PRE_MODEL_CHOICE_BLOCKERS_2_6_CLEARED_FOR_D82
D81_PRE_MODEL_CHOICE_BLOCKERS_NARROWED_WITH_EXACT_REMAINING_WORK
D81_BLOCKED_REQUIRING_SENIOR_PI_INTERVENTION
```

D81 is not an overall project close. It is a clearance phase for the later
two-candidate `lambda_CBL` posterior and economic comparison.
