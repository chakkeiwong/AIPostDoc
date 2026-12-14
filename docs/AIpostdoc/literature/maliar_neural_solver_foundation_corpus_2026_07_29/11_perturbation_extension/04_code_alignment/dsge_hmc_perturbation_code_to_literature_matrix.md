# `dsge_hmc` Perturbation Code-To-Literature Matrix

Code baseline: `4da47bb027d6b019d607b4c2f40af8ff8aef3d36`

Status meanings:

- `IMPLEMENTED`: executable code exists in the inspected baseline.
- `DOCUMENTED_ONLY`: a mathematical/diagnostic specification exists, but the
  repository search found no executable implementation of that construction.
- `ABSENT`: neither an implementation nor a source-faithful documented method
  was found in the inspected scope.
- `CONJECTURAL`: proposed by this survey; not established by literature or code.

| Capability | Literature anchor | Local evidence | Status | Exact boundary |
| --- | --- | --- | --- | --- |
| first-order local policy coefficients | SGU (2004) and linear RE literature | `src/dsge_hmc/solvers/perturbation.py`, `_tf_first_order_solve` | `IMPLEMENTED` | local deterministic-center solution subject to QZ/BK checks |
| second-order curvature and volatility correction | SGU (2004) | `perturbation.py`, `_tf_second_order_solve`; `ModelSolution` tensors | `IMPLEMENTED` | no third or higher perturbation order in the inspected solver |
| differentiable coefficient map over parameters | implicit differentiation of local coefficient equations | `perturbation.py` VJP/adjoint code | `IMPLEMENTED` | derivative correctness does not widen the state domain |
| reason-coded parameter-row admissibility | determinacy/conditioning/residual logic | `perturbation_domain.py`; `perturbation_domain_contracts.py` | `IMPLEMENTED` | screens parameter rows, not every state point or path |
| first/second/volatility coefficient-equation residual checks | SGU coefficient systems | domain classifier residual fields and thresholds | `IMPLEMENTED` | coefficient residual is not a fresh equilibrium residual over a broad state domain |
| coefficient finiteness/explosion screen | numerical admissibility | domain classifier | `IMPLEMENTED` | magnitude threshold is a diagnostic, not accuracy proof |
| pruned second-order state transition and controls | Kim et al. (2008); Andreasen et al. (2018) | `models/sgu.py` pruned helpers; pruned value/filter adapters | `IMPLEMENTED` | pruning is downstream simulation semantics, not a correction of Taylor coefficients |
| perturbation-supervised value pretraining | local synthesis already in code | `solvers/neural/_base_solver.py`, `pretrain` | `IMPLEMENTED` | masked value MSE to `g_x`, `G_xx`, `g_ss`; teacher agreement is not equilibrium validation |
| first-order-to-second-order curriculum | optimization heuristic | `_base_solver.py`, `curriculum_frac` and linear/full steps | `IMPLEMENTED` | inherited heuristic, not literature proof of optimal curriculum |
| residual-correction architecture `f_pert + NN` | generic correction idea | `_base_solver.py`, `perturbation_corrected` path | `IMPLEMENTED` | single perturbation branch; no chart atlas or admissibility gate in policy evaluation |
| local residual and residual-jet diagnostics | differentiated equilibrium residual | Chapter 7 propositions and local evaluation infrastructure | `IMPLEMENTED_OR_MODEL_SCOPED` | a-posteriori local diagnostic, not a global reference |
| deterministic-path perturbation-jet comparator | Ajevskis | Chapter 7, “Pathwise Perturbation Jet Evaluation” | `DOCUMENTED_ONLY` | repository-wide source/test search found no executable pathwise perturbation solver |
| third/fifth/arbitrary-order coefficients | SGU recursion; Levintal; Andreasen et al. | no inspected solver implementation | `ABSENT` | higher order would not by itself widen global validity |
| change-of-variable perturbation | Fernandez-Villaverde and Rubio-Ramirez | no inspected implementation | `ABSENT` | transformation must be model-specific and validated |
| Den Haan--De Wind stable nonlinear approximation | Den Haan and De Wind | no inspected implementation | `ABSENT` | stable paths alone cannot promote teacher accuracy |
| transformed perturbation basis | Blasques and Nientker | no inspected implementation | `ABSENT` | decay parameter requires independent residual/reference checks |
| risky-steady-state center | Coeurdacier, Rey, and Winant | no inspected implementation | `ABSENT` | risky center is not an ergodic/global solution |
| extended perturbation: nonlinear certainty-equivalent path plus local stochastic correction | Andreasen and Kronborg | no inspected implementation | `ABSENT` | distinct from generic decoder transforms; the paper's smooth ZLB application solves a stated modified policy rule |
| Taylor projection at arbitrary centers | Levintal | no inspected implementation | `ABSENT` | current residual jets diagnose a neural policy; they do not solve local polynomial coefficients at arbitrary centers |
| Markov-switching perturbation coefficients | Foerster et al. | no inspected implementation | `ABSENT` | OccBin/model-regime code elsewhere would not establish this coefficient method |
| heterogeneous-agent distributional perturbation | Reiter; Bayer--Luetticke; Bhandari et al. | no inspected implementation | `ABSENT` | current finite-state SGU coefficient solver is a different target |
| multiple perturbation charts with hard/smooth admission | cross-source synthesis | none | `CONJECTURAL` | no direct economic paper inspected validates the proposed atlas |
| residual-trained neural correction for each chart | Maliar residual learning plus local-chart literature | single-branch correction exists; multi-chart version does not | `CONJECTURAL_EXTENSION` | must train on equilibrium residuals, not only teacher labels |
| free neural branch where no chart is admissible | survey synthesis | none | `CONJECTURAL` | cannot be called global without independent broad-domain evidence |

## Correct Baseline Verdict

It is wrong to describe the local baseline as “only first- and second-order
perturbation.”  The code already contains first/second-order coefficients,
volatility shifts, parameter-row admissibility, pruned downstream semantics,
supervised neural warm starts, a first-to-second-order curriculum, a
single-branch perturbation correction architecture, and residual-jet
diagnostics.  The pathwise comparator is mathematically documented but was not
found as executable code.

The actual frontier is broader source-faithful local charts, state-aware chart
admission, and residual-based correction/validation.  Those are research
hypotheses, not repaired code or accepted defaults.
