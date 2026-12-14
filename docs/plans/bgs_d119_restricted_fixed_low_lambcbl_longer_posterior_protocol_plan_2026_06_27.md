# BGS D119 Restricted Fixed-Low `lamb_cbl` Longer Posterior Protocol Plan

Date: 2026-06-27

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Phase Objective

D119 continues from D117/D118. D117 repaired a diagnostic-contract bug by
demoting walker-wise R-hat for coupled emcee/DIME walker output to
explanatory-only and replacing it with finite/movement, integrated-time, and
independent-replicate compatibility diagnostics. D118 decided that active
`lamb_cbl` should not be in the next main posterior lane; it remains a separate
model-design/boundary-identification lane.

D119 asks whether the restricted fixed-low-`lamb_cbl` main lane is strong
enough for a senior-PI-readable restricted-candidate report and, if not, which
remaining diagnostic or source-backed node blocks final code/doc readiness.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_restricted_candidate_or_honest_blocked_report` |
| current board state | D114 current-best restricted candidate; D117 repaired DIME diagnostic contract; D118 routed active `lamb_cbl` to a separate model-design lane. |
| winning line | Produce a final restricted-candidate code/report package if longer DIME diagnostics pass; otherwise produce an exact D119 blocked report and next source-backed nodes without claiming overall BGS completion. |
| current move value | A longer Lane-A posterior diagnostic is the first required move before shock/counterfactual or final empirical claims. |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Under the D117 repaired diagnostic contract, does the D75-D/D76/D110 restricted fixed-low-`lamb_cbl` candidate support a longer bounded posterior diagnostic good enough for a restricted-candidate report? |
| baseline/comparator | D117-A2 Lane-A four-replicate preflight (`64 x 192`, finite/moving, acceptance `0.3364`-`0.3583`, worst watched median spread/pooled sd `0.6397`) and D114 current-best restricted candidate. |
| primary criterion | Two or more package-local longer independent DIME ensembles are finite/moving, have acceptable acceptance, interpretable integrated-time diagnostics, compatible watched-parameter summaries, and no severe log-probability neighborhood disagreement. |
| veto diagnostics | missing D117/D118/D115 inputs, setup dimension mismatch, nonfinite log probabilities, zero movement, artifact overwrite ambiguity, source YAML/data/model edits, old walker-wise R-hat promoted back to a primary gate, or treating this as full-54/active-`lamb_cbl` truth. |
| explanatory diagnostics | acceptance, log-probability quantiles, integrated autocorrelation time, `nsteps/(50*tau)`, between-replicate watched-parameter spread, selected posterior summaries, runtime manifest, and old walker-wise R-hat only as non-authoritative context if computed. |
| not concluded | No full active 54-parameter BGS model, no active `lamb_cbl` repair, no proof liquidity effects are zero, no shock extraction, no counterfactual readiness, no QE/CBL headline replication, no final unique BGS truth unless separate final gates pass. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d119_restricted_fixed_low_lambcbl_longer_posterior_protocol_2026_06_27/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D119 explicitly starts from D117/D118, not the older D115 walker-wise R-hat blocker. |
| proxy metric promoted | PASS: integrated-time and replicate compatibility are primary for this bounded restricted-candidate diagnostic, not proof of final BGS truth or full posterior convergence. |
| hidden active-`lamb_cbl` overclaim | PASS: fixed-low `lamb_cbl` and 45-row restrictions remain explicit nonclaims. |
| stale method contract | PASS: old walker-wise R-hat remains explanatory-only for coupled DIME ensembles. |
| missing stop conditions | PASS: stop only at timebox, final gates, true boundary, or exact veto with no safe repair. |
| unfair comparison | PASS: D119 compares against D117-A2 under the same Lane-A surface and sampler contract. |
| artifact not answering question | PASS: HDF/TSV/JSON outputs directly test finite/movement, tau, acceptance, log-probability, and replicate compatibility for the chosen restricted lane. |

Audit verdict:

```text
D119_PLAN_AUDITED_RESTRICTED_LONGER_POSTERIOR_WITH_REPAIRED_CONTRACT
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| 45-dimensional restricted surface | D75-D/D76/D110/D114 | current-best runnable restricted candidate | overclaimed as full BGS | fixed-row nonclaims in every result | reviewed baseline |
| fixed-low `lamb_cbl=0.149` | D75-D/D114/D118 | D118 rejects active `lamb_cbl` for main lane | hides CBL boundary/model-design issue | D120 retained separately | reviewed restriction |
| DIME/emcee sampler path | D91/D110/D117 | closest author-style pydsge path currently runnable | sampler-specific geometry could mislead | independent replicate diagnostics and tau | reviewed default |
| two 2048-step replicates first | D117 timing and diagnostics | multi-hour, bounded, materially longer than `192` preflight | insufficient for final posterior validity | tau and replicate compatibility after run | hypothesis ladder |
| watched-parameter threshold `spread/sd <= 2.5` | D117-A2/B2 | catches large replicate incompatibility without using walker-wise R-hat | can miss tail/multimodal issues | top watched-spread table | preflight criterion |

## Work Order

1. Create D119 package-local runner and artifact directory.
2. Run D119-A1: two independent `64 x 2048` Lane-A DIME ensembles from the
   D117/D110 restricted setup.
3. Analyze acceptance, finite/movement, tau adequacy, log-probability
   neighborhoods, and watched-parameter replicate compatibility.
4. If D119-A1 passes as a restricted-candidate diagnostic, write a
   restricted-candidate report/update with code paths and nonclaims; if time
   remains, run a same-lane confirmatory or posterior-summary node only if it
   stays inside this evidence contract.
5. If D119-A1 fails, localize the failure and pursue the next safe
   source-backed or method-backed node inside the 8-hour envelope.
6. At timebox or true boundary, write a D119 phase close record, gap ledger
   update, and senior-PI readout.

## Node Discovery Protocol

New nodes discovered during D119 are classified as:

```text
EXPAND_NOW
RECORD_AND_DEFER
STOP_AND_ESCALATE
```

`EXPAND_NOW` is allowed only when the node directly blocks or materially repairs
restricted-candidate posterior/report readiness and remains package-local,
bounded, and source/method-backed. Active `lamb_cbl` model redesign, shock
extraction, counterfactuals, source YAML/data/model edits, and final BGS truth
claims are outside D119.

## Close Conditions

```text
D119_RESTRICTED_POSTERIOR_DIAGNOSTIC_SUPPORTS_RESTRICTED_CANDIDATE_REPORT
D119_RESTRICTED_POSTERIOR_BLOCKED_WITH_EXACT_DIAGNOSTIC_OR_SOURCE_NODE
D119_TIMEBOX_REACHED_WITH_USEFUL_READOUT_AND_SAFE_NEXT_FRONTIER
```

D119 is not overall BGS completion unless both final code and final document
gates pass. A D119 blocked or restricted-candidate report must not be labeled
overall goal achieved.
