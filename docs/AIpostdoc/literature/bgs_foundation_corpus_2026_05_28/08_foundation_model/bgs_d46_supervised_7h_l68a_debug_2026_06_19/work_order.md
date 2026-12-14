# D46 Supervised Timed Worker Work Order

Date: 2026-06-19

Work order ID: `BGS-D46-SUPERVISED-7H-L68A-PYDSGE-DEBUG`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: 7 hours authorized; local execution may close earlier only at a true
boundary or if the objective reaches a useful verdict.

## Objective

Create and test a package-local pydsge L68-A variant corresponding to the
planning-leading BGS candidate `L64-A/L68-A/EQ8-A`, compare it against the
official pydsge/YAML `L64-A/L68-B/EQ8-A` lane, and close with either a
defensible next final-model candidate/debug step or a named blocker.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` or `honest_non_identifiability_report` |
| current board state | D43 official pydsge YAML L68-B short mechanics passed; D44 found L68 mismatch; D45A selected package-local L68-A pydsge variant/alignment lane before longer sampler work. |
| winning line | local L68-A variant -> exact diff audit -> setup/loglike gate -> bounded short mechanics -> L68-A/L68-B branch comparison -> final-candidate package or named blocker |
| current move value | tests whether the source-favored planning-leading L68-A branch can be made executable in pydsge without conflating it with official YAML L68-B evidence |

## Allowed Work

- Create package-local copies of the official BGS YAML and data.
- Create package-local L68-A YAML variant by replacing only the new-bankers net
  worth row from total `k,b` to bank-held `kb,bb`.
- Run bounded pydsge setup/import/data/prep-estimation diagnostics.
- Run finite prior-start log-likelihood diagnostics for official L68-B and
  package-local L68-A lanes.
- If gates pass, run bounded short sampler mechanics diagnostics comparable to
  D43 but not longer than the authorized work order.
- Write progress ledger, node cards, comparison tables, supervisor review,
  senior-PI readout, and close record.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion or branch truth claim.
- No external disclosure or Claude review of raw repo contents.
- No unbounded posterior/MCMC/convergence run.
- No counterfactual replication, shock extraction, QE headline claim, or final
  BGS truth claim unless the close criteria explicitly pass.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the L68-A pydsge lane run through the same bounded pre-MCMC and short-mechanics gates as the official L68-B lane, and what does that imply for final-model debugging? |
| baseline/comparator | Official D43 pydsge YAML `L64-A/L68-B/EQ8-A`; D44/D45A semantic audit/decision; planning-leading Dynare `cand_l64a_l68a_eq8a`. |
| primary criterion | L68-A local variant passes exact diff, setup, finite loglike, and optional short mechanics gates without source edits or unexpected contract drift. |
| veto diagnostics | source edit; nonlocal diff; setup failure; dimension/prior/observable drift; finite loglike collapse; backend corruption; final truth overclaim. |
| explanatory diagnostics | hashes, YAML diff, setup metadata, finite loglike distribution, L68-A vs L68-B comparison, optional backend diagnostics. |
| not concluded | posterior validity, convergence, parameter estimates, pydsge-Dynare equivalence, branch truth, final BGS truth, QE/counterfactual replication. |
| preserving artifact | D46 package directory and close record. |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | `progress_ledger.md` first row |
| after local variant | `l68a_variant_diff.md`, local YAML/data hashes |
| after setup/loglike | `run/d46_setup_loglike_result.json`, comparison TSV |
| after optional short runtime | backend summary and run result JSON |
| node found | `node_cards/*.md` |
| end | `supervisor_review.md`, `senior_pi_readout.md`, `close_record.md` |

## Close Requirements

The close must state whether D46 produced a viable L68-A pydsge candidate lane,
a final-candidate package with limits, or a precise blocker. It must include
non-claims and a next frontier.
