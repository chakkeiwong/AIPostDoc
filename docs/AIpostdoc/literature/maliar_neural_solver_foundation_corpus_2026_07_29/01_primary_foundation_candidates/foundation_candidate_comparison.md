# Foundation Candidate Comparison

Date: 2026-07-30
Status: `THREE_STAGE_FOUNDATION_LADDER_SELECTED`

## Decision Question

Which model should reveal whether a proposed change improves the published
Maliar method, and which model should reveal whether that change matters for a
DSGE solver used in likelihood-based inference?

The distinction matters because a low residual in a convenient DSGE example
does not establish fidelity to the published method, while an exact
consumption-saving reproduction does not establish useful derivatives or
likelihood behavior in a DSGE application.

## Comparison Criteria

| Criterion | Maliar consumption-saving | DEQN analytical | Local SmallNK | DEQN benchmark |
| --- | --- | --- | --- | --- |
| Fidelity to Maliar equations and AiO estimator | High | Low | Medium at estimator identity only | Low |
| Fidelity to published companion code | High, subject to recorded notebook defect | N/A | N/A | N/A |
| Independent solution or strong reference | Residual/quadrature reference available; no local policy oracle yet | Analytical policy in author code | Local perturbation and canonical residual reference | No simple independent solution |
| Direct comparison with another neural solver | Low | High | Medium | High |
| Relevance to parameter-conditioned DSGE inference | Low | Low | High | Medium |
| Constraint-boundary coverage | High | Low to medium | Low | High |
| Source/code tractability before training | High | High | Medium because shared checkout is dirty | Low |
| Current executable readiness | No: no adapter and notebook defect unresolved | No: captured code not executed | No stable baseline: required branch split exists only in an expired isolated snapshot | No: environment and weights not validated |

## Selected Ladder

### Stage A: Source-Faithful Method Reproduction

Use the Maliar consumption-saving example as the primary method benchmark.
The reproduction target is the published Euler condition, Fischer--Burmeister
constraint representation, independent two-draw AiO identity, state domain,
and accurate fresh residual assessment described in the paper. The notebook is
an implementation witness, but its permanent/transitory shock argument swap is
not part of the mathematical target.

The first question is therefore not whether a new architecture lowers a
SmallNK training loss. It is whether the plain implementation recovers the
paper's stated residual object on the paper's own economic example. A proposed
extension that fails here cannot be described as an improvement to the Maliar
method.

### Stage B: Direct Neural-Solver Accuracy Control

Use the DEQN analytical example as the first external neural-solver control.
It supplies something the Maliar example currently lacks locally: an explicit
analytical policy rule in author code. This stage asks whether a candidate
mechanism transfers across residual-learning formulations without confusing a
change in model, architecture, or training distribution with a general gain.

### Stage C: Downstream DSGE Relevance

Use local SmallNK only after Stages A and B pass. Its value is downstream
relevance: it already has parameter conditioning, perturbation/canonical
references, and filter/HMC interfaces. Its limitation is equally important.
The local system is not an exact implementation of the official Dynare
`gali_2015.mod`; it is a reduced local model in the same three-equation family.
Results must therefore be reported as local SmallNK evidence, not as a
replication of Galí (2015) or the official Dynare example.

## Decision

The selected primary foundation is Maliar--Maliar--Winant (2021), and the
selected primary reproduction model is its one-agent consumption-saving
example. DEQN's analytical model is the selected direct accuracy control.
SmallNK is retained as a secondary target-relevance benchmark with an explicit
source-identity limitation.

No candidate is currently executable under a stable, reviewed baseline. The
next step is to prepare source-faithful baseline specifications and independent
evaluators, not to train a candidate extension.
