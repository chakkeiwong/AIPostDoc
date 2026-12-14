# BGS D46 Supervised 7h L68-A pydsge Debug Plan

Date: 2026-06-19

Master-program row: `0.859EH`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

User authorization:

```text
I authorize a 7-hour supervised BGS debugging run under
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL.

Scope: D46 package-local L68-A pydsge variant/alignment preflight and, if gates
pass, bounded setup/loglike/short-runtime branch comparison diagnostics.

Allowed: package-local copies/variants, no source edits, bounded pydsge/Dynare
diagnostic commands, progress ledger, node cards, supervisor close record.

Forbidden: source YAML/data/model edits, external disclosure, branch deletion,
unbounded posterior/MCMC, final BGS truth claims unless the declared close
criteria pass.
```

## Objective

Execute a supervised D46 debugging block that tries to move from the current
D45A board state toward either:

```text
FINAL_MODEL_CANDIDATE_WITH_LIMITS
```

or:

```text
NO_FINAL_MODEL_YET_BECAUSE_<named blocker>
```

The immediate technical objective is narrower: create and test a package-local
pydsge L68-A variant corresponding to the planning-leading Dynare candidate
`L64-A/L68-A/EQ8-A`, compare it against the official pydsge/YAML
`L64-A/L68-B/EQ8-A` lane, and decide whether the L68-A pydsge lane can enter
the same bounded D37-D43 mechanics ladder.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a package-local pydsge L68-A variant be built and run through bounded setup/loglike/short-runtime diagnostics without source edits, and does it narrow the path toward a final BGS model or expose a precise blocker? |
| baseline/comparator | Official source YAML/data lane `L64-A/L68-B/EQ8-A` used in D37-D43; D44 semantic audit; D45A lane decision; planning-leading Dynare candidate `cand_l64a_l68a_eq8a`. |
| primary criterion | Package-local L68-A variant passes source-copy integrity, exact one-row L68 replacement audit, pydsge setup, finite prior-start loglike diagnostic, and, only if those pass, a bounded short sampler or equivalent mechanics check with readable backend diagnostics. |
| veto diagnostics | source YAML/data/model edited; L68 replacement touches any row besides line 68; setup fails; pydsge dimension/prior/observable contract diverges unexpectedly; finite-start diagnostic collapses; short runtime corrupts backend or yields nonfinite log-probs; branch truth/final model overclaimed. |
| explanatory diagnostics | source vs local hashes, row-level YAML diff, setup metadata, finite log-prob table, L68-A vs L68-B comparison table, optional short backend summary, node cards for new blockers. |
| not concluded | no posterior validity, convergence, parameter estimates, shock extraction, counterfactual replication, headline QE claim, pydsge-Dynare equivalence, branch truth, or final BGS truth unless stricter final-candidate criteria pass. |
| preserving artifact | D46 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d46_supervised_7h_l68a_debug_2026_06_19/`. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: baseline is official D43 pydsge L68-B lane, not the final candidate by assumption. |
| proxy metric risk | PASS: sampler mechanics can only nominate executable viability; branch truth requires source/runtime synthesis. |
| missing stop conditions | PASS: stop at source-edit, row-diff, setup, finite-loglike, backend, branch-choice, or timebox boundary. |
| unfair comparison | PASS_WITH_LIMITS: L68-A and L68-B use identical data/setup code except one package-local YAML row. |
| hidden assumptions | PASS_WITH_LIMITS: line 68 bank-held substitution is hypothesis L68-A, not truth; exact pydsge parser effects must be measured. |
| artifact-answer mismatch | PASS: artifacts directly answer whether the L68-A pydsge lane is executable enough for the next ladder. |

Execution may proceed inside the authorized scope.

## Work Blocks

| block | target duration | action | pass condition |
| --- | --- | --- | --- |
| D46-0 | 0:00-0:30 | work order, package scaffold, source-copy/hash audit | package ready; no source edit |
| D46-1 | 0:30-1:30 | exact L68-A local YAML variant and diff contract | one-row line-68 replacement only |
| D46-2 | 1:30-2:30 | setup/import/data/prep estim comparison | L68-A setup reaches same observable/prior/dimension contract or named blocker |
| D46-3 | 2:30-4:00 | finite prior-start loglike comparison | enough finite starts for bounded mechanics or named loglike blocker |
| D46-4 | 4:00-5:30 | short runtime mechanics if D46-3 passes | readable backend, finite log-probs, acceptance evidence |
| D46-5 | 5:30-6:30 | branch comparison synthesis or bounded repair | L68-A vs L68-B consequence table or node-card blocker |
| D46-6 | 6:30-7:00 | supervisor review and close | senior-PI readout and next frontier |

## Node Discovery Protocol

New ambiguities must be recorded under `node_cards/` before expansion. The
supervisor may classify them as:

```text
EXPAND_NOW
RECORD_AND_DEFER
STOP_AND_ESCALATE
```

## Forbidden Claims And Actions

- No source YAML/data/model edit.
- No branch deletion.
- No external disclosure.
- No unbounded MCMC/posterior run.
- No final BGS truth claim unless declared final-candidate criteria pass.
- No pydsge-Dynare equivalence claim.
- No headline QE/counterfactual/shock-extraction claim.

## Result Location

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d46_supervised_7h_l68a_debug_2026_06_19/
```
