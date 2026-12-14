# Maliar Foundation And Benchmark Choice Result

Date: 2026-07-30
Status: `ROLE_SELECTION_COMPLETE_DERIVATION_AND_EXECUTABLE_FOUNDATION_PENDING`

## Outcome

The comparison no longer treats SmallNK as the unexamined canonical benchmark.
The selected research ladder separates three questions:

1. Maliar's consumption-saving example tests whether the published method was
   reproduced faithfully.
2. DEQN's analytical example tests policy accuracy against an external
   analytical neural-solver control.
3. Local SmallNK tests whether a surviving mechanism matters for a
   parameter-conditioned DSGE solver and later inference.

This separation prevents a convenient downstream model from substituting for
source reproduction. It also prevents a source reproduction from being
misread as evidence about likelihood or HMC behavior.

## Material Findings

### Companion notebook defect

The captured Maliar notebook defines its residual function with permanent and
transitory innovations ordered as `(e_q, e_p)` after return and discount
innovations, but its AiO objective supplies `(e_p, e_q)`. Since the two income
processes have different persistence and innovation scales, the call site is
wrong relative to the notebook's own definitions and the published shock
mapping. Future code must correct and test this order.

### SmallNK source identity

Official Dynare `gali_2015.mod` and local SmallNK share the NK Phillips curve,
dynamic IS, and Taylor-rule families. They are not the same model. The official
source includes natural-rate and natural-output definitions and a different
shock/Taylor-rule structure. Local SmallNK is therefore a project-specific
reduction and must not be reported as an exact Galí or official Dynare
replication.

### Executable readiness

No selected benchmark is ready for a new valid run, and the derivation-based
baseline has been specified but not implemented. The Maliar notebook has the
shock-order defect and no local independent evaluator. DEQN code has not been
executed in a pinned compatible environment. Shared `dsge_hmc` is heavily
dirty, and the required SmallNK target split survives only as an expired
isolated-snapshot specification.

## Decision Table

| Decision | Primary evidence | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Select Maliar consumption-saving as method benchmark | Published equations plus captured companion implementation | Role choice passes; executable veto remains | No independent local policy/equation evaluator | Prepare a dedicated Stage A adapter and evaluator under a new execution plan | Reproduction or solver correctness |
| Select DEQN analytical as direct accuracy control | Working paper and author analytical code at immutable commit | Source/code role passes; execution not checked | TensorFlow compatibility and exact paper-version parity | Pin an environment and run author-rule parity only after Stage A | DEQN superiority |
| Retain local SmallNK as downstream relevance benchmark | Local target audit, perturbation/canonical path, inference interfaces | Exact Galí/Dynare identity veto applies | Stable branch and target split absent | Recreate the explicit target branches only after Stages A--B | Official Dynare replication or HMC readiness |
| Begin training or HMC | Failed | Continuation veto: no stable executable foundation | Target-specific budget and implementation authority absent | Human decision on Stage A worktree and CPU budget | Any numerical or default promotion |

## Four Ledgers

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | The three benchmark roles and their order are now explained; independent reader judgment has not been obtained |
| Mathematical integrity | AiO independence, source residuals, target split, and notebook shock-order mismatch were checked; no new derivation or runtime was certified |
| Source fidelity | Published Maliar equations, author notebook, immutable DEQN code, and official Dynare Galí code are distinguished explicitly |
| Typography and rendering | Markdown structure and tables were checked; no TeX/PDF reader artifact was created in this bounded foundation-choice pass |

## Post-Decision Red Team

The strongest alternative is to use local SmallNK first because it already has
substantial engineering infrastructure. That would be cheaper initially, but
it would not answer whether the baseline is faithful to Maliar and could reward
extensions that exploit a local target defect. Source reproduction must come
first.

The role decision should be revised if a closer public DSGE benchmark with an
exact analytical or independently executable solution and direct Maliar-style
implementation is found. Nothing here establishes that the selected ladder is
globally optimal, only that it is the strongest defensible ladder among the
technically inspected candidates.

No model code, training, GPU, filtering, likelihood, HMC, posterior,
publication, commit, or push action was performed.
