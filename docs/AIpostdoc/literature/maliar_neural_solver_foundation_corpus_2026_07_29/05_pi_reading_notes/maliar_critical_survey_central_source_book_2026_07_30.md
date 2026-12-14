# Central Source Book for the Maliar Critical Survey

Date: 2026-07-30

This source book records the technical basis for the reconstructed survey. It
is not the reader-facing survey. A source marked `access-limited` supplies only
the claims stated under that boundary.

## Den Haan and Marcet (1990): Parameterized Expectations

**Access.** The four-page journal article is closed in OpenAlex, Semantic
Scholar, and RePEc. Stable bibliographic records and the abstract were checked;
the later full-text implementations in Judd, Maliar, and Maliar (2011) and
Valaitis and Villa were inspected. Status: `historical_anchor_access_limited`.

**Problem and target.** The method rewrites a stochastic Euler equation so that
its conditional-expectation component is an unknown deterministic function of
the current state. A parametric family approximates that expectation. Given the
current approximation, one simulates the model; the realized future quantities
form regression targets for updated coefficients. Iteration seeks a fixed point
between the function used to generate the path and the conditional expectation
estimated from that path.

**Contribution.** This changes the approximation target from the value or
policy function to an economically chosen conditional expectation. It also
makes simulation serve two roles: constructing the relevant state distribution
and supplying observations for the expectation regression.

**Limitation and relation to Maliar.** Functional form, regression conditioning,
integration error, and the policy-generated state distribution can all affect
the result. Maliar et al. inherit the idea that a conditional expectation is a
trainable object, but their AiO product changes how a squared conditional
residual is estimated. No detailed equation or numerical claim in the survey is
attributed to the inaccessible article beyond its checked abstract.

## Judd (1992): Projection Methods

**Access.** The journal full text is subscriber-only in the checked public
indexes. The article identity, pages, and role were checked; the projection
framework is corroborated by the technically inspected Judd et al. (2014)
implementation. Status: `historical_anchor_access_limited`.

**Method.** Projection begins with a finite-dimensional approximation to an
unknown function, substitutes it into the model's functional equation, and
chooses coefficients so that the resulting residual is small according to a
specified projection rule. Collocation makes the residual zero at selected
nodes; Galerkin and least-squares variants impose weighted residual conditions.

**Contribution and limitation.** Projection makes the approximation space,
domain, nodes, integration rule, and residual transparent. That transparency is
also the cost: tensor grids grow exponentially, and even sparse grids require
choices about domains and anisotropy. Neural residual learning replaces the
fixed basis and grid with a learned function and stochastic states, but it does
not eliminate the projection questions. It relocates them to architecture,
sampling distribution, optimizer, and validation.

## Judd, Maliar, and Maliar (2011): Stochastic Simulation Methods

**Source.** Full 39-page article inspected: Sections 2--6, numerical tables, and
accuracy discussion; DOI `10.3982/QE14`.

**Problem.** Conventional polynomial projection can become unstable when high-
order or highly correlated basis terms make the regression ill-conditioned.
The paper studies generalized stochastic simulation algorithms for dynamic
economic models and separates approximation, fitting, and integration choices.

**Algorithm.** Starting from a policy approximation, simulate states, evaluate
Euler-equation implications along the path, fit updated coefficients, and
iterate. The family includes ordinary least squares, regularized and numerically
stable regression procedures, alternative polynomial bases, and alternative
integration rules. The simulated cloud concentrates computation on the
high-probability part of the ergodic set.

**Evidence.** The growth-model exercises assess unit-free Euler-equation errors
on fresh simulation. They show that numerically stable fitting matters and that
low-node Monte Carlo integration can be a dominant error source. More accurate
quadrature can materially lower Euler errors even when the approximation and
state path are otherwise unchanged.

**Contribution.** The paper demonstrates that “simulation based” is not one
method: state selection, regression, regularization, and shock integration are
separate design decisions. It supplies the closest classical precursor to the
Maliar state-simulation logic.

**Limitation and comparison boundary.** A high-probability simulation domain
does not certify rare or boundary states. Its polynomial approximation and
least-squares update differ from stochastic-gradient neural training. Reported
Euler errors therefore motivate controlled component comparisons; they do not
rank the 2011 procedure against the 2021 neural solver.

## Judd, Maliar, Maliar, and Valero (2014): Smolyak, Anisotropy, and Domain

**Source.** Full 48-page working-paper version inspected: Sections 3--7 and
appendices on the adaptive domain; published DOI
`10.1016/j.jedc.2014.03.003`.

**Problem and method.** Smolyak interpolation replaces a tensor grid with a
sparse combination of lower-dimensional tensor products. The paper removes
repeated basis evaluations, permits dimension-specific approximation levels,
and uses simulated data plus principal components to fit a parallelotope around
the relevant state cloud. A derivative-free fixed-point iteration avoids the
repeated nonlinear solves required by time iteration in their examples.

**Evidence.** In representative- and multi-country growth models, the paper
reports mean and maximum unit-free Euler errors on 10,000 simulated states. At
fixed grid size, anisotropy and the adaptive domain reduce maximum errors by
roughly factors of five to ten in low dimension and up to orders of magnitude in
some multi-country comparisons. A ten-country, twenty-state model is reported
at about 45 minutes for the lower approximation level; the higher-level version
is much more costly.

**Contribution.** The paper makes two enduring points. Different dimensions
need not deserve equal approximation effort, and a compact domain improves fit
where the solution is evaluated. These are not uniquely neural insights.

**Limitation and relation to Maliar.** Domain adaptation from a simulated path
can inherit the current policy's blind spots. The sparse-grid method retains a
declared domain and systematic refinement, whereas Maliar uses stochastic
training points and a flexible function class. The paper supports hybrid state
coverage and structure-aware approximation, not the claim that a Smolyak grid
should replace a neural network in every high-dimensional model.

## Maliar, Maliar, and Winant (2021): All-in-One Neural Learning

**Source.** Published article inspected throughout Sections 2--5 and the
relevant equations; DOI `10.1016/j.jmoneco.2021.07.004`. The companion notebook
was inspected as an implementation witness.

**Problem and target.** The paper seeks a general neural framework for dynamic
models in which the training objective can come from lifetime reward, Euler and
Kuhn--Tucker conditions, or Bellman relations. Policies, values, or auxiliary
expectation functions are represented by neural networks and optimized at
stochastically generated states.

**AiO contribution.** If the economically relevant residual is
`r(s)=E[f(s,e)|s]`, its square can be written as the conditional expectation of
`f(s,e1)f(s,e2)` for conditionally independent draws. This removes the diagonal
variance term produced by squaring a finite sample mean. The identity requires
a common current state and parameters, conditional independence, integrability,
and the stated linear conditional-expectation form.

**Experiments.** The paper studies a constrained consumption-saving problem and
a Krusell--Smith economy. The examples show that the three learning routes can
be trained and that the approach can process a high-dimensional vector of
individual states. They do not isolate AiO against equal-budget integration
alternatives, establish global convergence, or provide a broad comparison with
independently tuned classical and neural solvers.

**Checked mathematical issues.** The exact Fischer--Burmeister function has the
correct complementarity zero set but is not classically differentiable at the
origin. The Bellman policy first-order condition implied by
`w'=R(w-c)+exp(y)` contains `beta R E[V_w(s')|s]`; the paper's equations
(31)--(32) omit `R` without stating `R=1` or redefining the derivative. Whether
this omission entered separate Bellman code was not checked. The companion
Euler notebook also swaps the permanent and transitory shock arguments in one
call; that is code evidence, not a defect in the published AiO identity.

**Contribution.** The novelty is not the first use of neural networks in a
dynamic model. It is the general residual-learning presentation, the AiO
operator for squared conditional means, and the demonstration that several
economic solution routes can be expressed in stochastic-gradient form.

## Azinovic, Gaegauf, and Scheidegger: Deep Equilibrium Nets

**Source.** Full 42-page 2019 author working paper and author repository
inspected; journal DOI `10.1111/iere.12575`. Journal-version identity is stable,
but wording and numbers are attributed to the working-paper version where used.

**Method.** One network approximates all recursive equilibrium functions. The
loss contains relative Euler conditions, Kuhn--Tucker conditions, market and
transition relations. Training alternates simulated episodes with minibatch
Adam updates. Softplus outputs enforce some nonnegativity restrictions; other
conditions enter as penalties.

**Model and evidence.** The main overlapping-generations model has 60 cohorts,
aggregate uncertainty, and borrowing constraints, yielding about 120 state
dimensions. The working paper reports average relative Euler errors around
`10^-4` for a densely connected two-hidden-layer network and evaluates errors
on long simulations. It then studies age-specific consumption responses and a
version with illiquid capital and a liquid bond.

**Contribution.** DEQN makes the residual-system idea concrete for a large
equilibrium with kinks and irregular simulated state geometry. It demonstrates
episode refresh, joint output learning, relative residual scaling, and partial
constraint enforcement.

**Limitations.** Its architecture and training controls are selected through
numerical experimentation, not a convergence theorem. Accuracy is concentrated
on the simulated distribution. Model, loss, architecture, and computing setup
differ from Maliar's experiments, so residual magnitudes do not establish a
ranking. DEQN predates the published Maliar article even though publication and
working-paper timelines overlap; it should be treated as a parallel lineage,
not simply a response to the 2021 paper.

## Han, Yang, and E: DeepHAM

**Source.** Full 37-page arXiv paper inspected: Sections 2--6 and Appendices B--D;
arXiv `2112.14377`.

**Problem.** A heterogeneous-agent economy has a distribution as part of its
state. Feeding the ordered vector of all agents into a network wastes the
permutation symmetry, while selecting a few conventional moments may discard
decision-relevant information.

**Method.** DeepHAM learns generalized moments
`Q_t=N^{-1} sum_i Q(s_it)`. The encoding function `Q`, value function, and policy
function are neural. An outer round first simulates the stationary distribution
under the current policy, then updates the value estimate from realized utility,
then optimizes the policy over a multi-period simulated horizon with a terminal
value. Policy and value use separate learned moment representations in the
reported algorithm.

**Evidence.** In Krusell--Smith and more complex heterogeneous-agent models,
DeepHAM compares Bellman errors with selected moment choices and classical KS
solutions. It also applies the framework to a constrained-efficiency problem.
The numerical results support the feasibility and value of learned,
permutation-invariant distribution summaries on those examples.

**Contribution and limitation.** DeepHAM attacks representation directly rather
than merely adding network width. But it changes both the solution formulation
and the model representation relative to Maliar: it is value/policy learning
with learned moments, not AiO Euler-residual fitting. Its Bellman-error
comparisons therefore motivate representation experiments but do not isolate a
general solver improvement.

## Valaitis and Villa: Machine-Learning Projection

**Source.** Full 56-page Chicago Fed working paper inspected: Sections 2--6 and
online appendix; DOI `10.21033/wp-2022-19`.

**Method.** The paper explicitly follows the stochastic parameterized-
expectations lineage. It replaces polynomial expectation regressions with a
neural network, simulates states under the current approximation, trains the
network on conditional-expectation targets, and repeats until the solution and
simulated moments stabilize. Moving bounds and a staged learning phase are used
to keep early simulations viable.

**Application and evidence.** The application is an optimal debt-maturity model
with highly collinear state variables. The paper compares its neural
expectations algorithm with a condensed PEA and reports forecast errors,
moments, and runtime. The authors attribute speed gains partly to avoiding
repeated costly regression operations in the condensed method.

**Contribution and limitation.** This paper supplies the clearest bridge from
classical PEA to modern neural approximation. It shows that “neural” need not
mean direct equilibrium-residual minimization. The application, initialization,
and moving-bound procedure are specialized, and its comparison does not isolate
network representation from every other algorithmic difference.

## Eftekhari and Scheidegger: High-Dimensional Model Representation

**Source.** Full 26-page paper inspected: Sections 1--7; DOI
`10.1137/21M1392231`.

**Method.** Within time iteration, policy functions are decomposed into sums of
low-dimensional component functions using high-dimensional model
representation. Each component is approximated on an adaptive sparse grid;
vectorization and hybrid parallelism accelerate interpolation and nonlinear
solves.

**Evidence.** The test family is smooth and irreversible-investment variants of
an international real-business-cycle model. The paper reports global solutions
up to 300 continuous state variables and strong scaling to roughly 1,000 compute
nodes. Adaptive refinement reveals which component interactions require
resolution.

**Contribution and limitation.** The paper shows that explicit low-order
interaction structure can beat generic high-dimensional approximation when the
economy has that structure. It also retains systematic grid refinement and
conventional time iteration. The large-scale hardware and IRBC target differ
substantially from the Maliar examples, so its dimensional achievement is not a
controlled neural-versus-sparse-grid result.

## Azinovic and Zemlicka: Economic Architecture and Homotopy

**Source.** Full 28-page arXiv paper inspected: Sections 2--4 and appendices;
arXiv `2303.14802`.

**Method.** The paper places market clearing and borrowing restrictions inside
the network computation when possible. For portfolio problems, it solves a
one-asset economy first and gradually adds assets, supplies, loss weights, and
relaxes masks or constraints. Each nearby problem initializes the next.

**Evidence.** The overlapping-generations applications use thousands of
parallel simulated trajectories and report distributions of relative Euler/KKT
errors. The homotopy permits a 121-state, three-asset example that otherwise
tends toward spurious bang-bang portfolio policies. Reported out-of-sample tests
simulate forward without further training, but remain close to the final
policy's ergodic distribution.

**Contribution.** Economic identities can be made exact rather than bargained
against in a weighted loss; continuation can prevent an early bad policy from
generating states that destabilize later training.

**Correction and limitation.** The paper states that its exact
Fischer--Burmeister formula is differentiable. That statement is wrong at the
origin, although the zero set is correct and the function is semismooth. The
architectural and homotopy contributions survive this correction. The evidence
does not show that continuation is always needed or that one schedule is
optimal.

## Wu et al.: Deep-MacroFin

**Source.** Full 30-page arXiv v4 inspected: Sections 3--5 and model appendices;
arXiv `2408.10368`.

**Target and method.** Deep-MacroFin addresses continuous-time PDE/HJB systems,
not the discrete-time conditional expectations central to Maliar. Networks
represent unknown functions; automatic derivatives enter PDE residuals;
equations and constraints form the training loss. A time-stepping continuation
introduces a transient problem to stabilize nonlinear stationary HJB training.

**Evidence.** The paper benchmarks basic PDEs, free-boundary problems,
neoclassical growth, a Lucas orchard, and continuous-time macro-finance models.
It reports function and derivative norms against analytic or numerical
solutions where available, free-boundary violations, dimensional scaling, and
resource measures. Its appendices include tests up to 100 dimensions for PDE
benchmarks and economic examples up to 50 dimensions.

**Contribution and limitation.** It is useful evidence that derivative accuracy,
free boundaries, and continuation deserve explicit diagnostics. Its continuous-
time target, PDE residuals, and hardware comparisons are not commensurable with
AiO. It is a method-family comparator, not a direct performance ranking.

## Rainforth et al.: Nested Monte Carlo

**Source.** Full 27-page ICML paper inspected, including convergence theorems
and appendices; arXiv `1709.06181`.

**Finding.** Plugging a finite inner Monte Carlo estimate into a nonlinear outer
function generally creates bias. Keeping the inner sample size fixed while
increasing only outer samples need not converge to the desired nested target.
The paper gives consistency and mean-square-error results under continuity,
Lipschitz, differentiability, and moment conditions and discusses the resulting
allocation of inner and outer samples.

**Relation to Maliar.** A squared sample mean is exactly this danger in a simple
form: its expectation equals the square of the conditional mean plus conditional
variance divided by the inner sample size. AiO exploits the special quadratic
form to remove the diagonal term with two independent draws. Rainforth et al.
do not analyze the Maliar solver or prove that every nonlinear economic
expectation admits an AiO-like shortcut.

## Pascal (2024): Bias-Corrected Monte Carlo Operator

**Source.** The published article is closed; the revised working-paper
propositions and appendices recorded in the corpus technical synthesis were
inspected. DOI `10.1016/j.jedc.2024.104853`.

**Method.** With `N` conditionally independent residual evaluations, the
ordinary square of the sample mean includes diagonal products. Removing those
terms gives the off-diagonal U-statistic
`[N(N-1)]^{-1} sum_{i != j} f_i f_j`, an unbiased estimate of the square of the
conditional mean under the required moments and independence.

**Contribution and boundary.** Maliar's two-draw AiO is the smallest member of
this family. More draws reuse all off-diagonal pairs and may improve variance at
a higher evaluation cost. The estimator can be negative in finite samples.
Stronger minimum-variance claims in the paper use additional distributional and
covariance assumptions and cannot be exported automatically to kinked economic
residuals.

## Kase, Melosi, and Rottner; Winberry: Downstream Estimation

**Sources.** Full Kase et al. working paper and full Winberry (2018) article
inspected in their solution and estimation sections.

Kase et al. learn parameter-conditioned equilibrium functions and use them in a
nonlinear heterogeneous-agent estimation workflow. Winberry compresses the
cross-sectional distribution into a finite parametric representation and
connects solution, simulation, likelihood construction, and Bayesian
estimation.

These papers explain why repeated solution over parameter values and downstream
statistical behavior can matter. They do not establish that a lower neural
training loss yields a more accurate likelihood or posterior, and they do not
validate a local HMC implementation. In this survey they supply context and a
reason to preserve parameter conditioning as a later research question, not a
criterion for ranking the 2021 solver.

## Conditional Cross-Domain Sources

Sobolev training uses derivative observations in supervised approximation;
GradNorm balances task losses by gradient magnitudes; PCGrad projects conflicting
task gradients. Their full papers were inspected. They supply mechanisms for
candidate derivative or multi-equation training, but they do not solve dynamic
economic models and do not show that these changes preserve an equilibrium
target. They remain conditional transfer hypotheses, not direct improvements
established by the economics literature.
