# Canonical Study Copy: Maliar--Maliar--Winant (2021)

This is a learner substrate, not final prose or a replication claim. Equation
numbers and section references follow the published paper. The local PDF is the
rendered source witness; PDF extraction remains non-certifying.

## Sequence

1. **Dynamic problem and stationary decision rule**

   Section 2.1, Definition 2.1, equations (1)--(4): exogenous transition
   (m_{t+1}=M(m_t,\epsilon_{t+1})), endogenous transition
   (s_{t+1}=S(m_t,s_t,x_t,m_{t+1})), feasible choice (x_t\in X(m_t,s_t)),
   reward (r(m_t,s_t,x_t)), and discounted lifetime reward.

   The approximation target is a time-invariant decision rule
   (x_t=\varphi(m_t,s_t;\theta)) on a relevant domain.

2. **Lifetime-reward objective**

   Section 2.2, equations (5)--(8): finite-horizon simulation is converted to
   an expectation over a random initial state and future shock path. For this
   objective, the nested expectations can be merged by drawing a composite
   random variable.

3. **Euler equations and residual objective**

   Section 2.3, equations (9)--(12), Definitions 2.5--2.7: Euler conditions are
   conditional expected residual equations. Random state draws create an outer
   expectation; future shocks create an inner expectation. The target is a
   weighted sum of squared conditional expected residuals.

4. **AiO two-draw identity**

   Section 2.3, equation (11) and Definition 2.7: for independent identically
   distributed shock draws \(\epsilon_1,\epsilon_2\),
   \[
     (\mathbb E_\epsilon f(\epsilon))^2
     = \mathbb E_{\epsilon_1,\epsilon_2}
       [f(\epsilon_1)f(\epsilon_2)].
   \]
   This is an identity for the target expectation under the stated probability
   conditions. A finite minibatch estimate remains stochastic and does not
   certify the solution.

5. **Bellman residual objective**

   Section 2.4, Definition 2.8 and equations (13)--(17): the value function and
   decision rule are trained jointly. The max operator is handled through FOCs,
   envelope conditions, or direct optimization, with residual minimization and
   policy optimality combined in one expectation objective.

6. **Occasionally binding constraints**

   Section 4, equations (20)--(32): the consumption-saving example uses
   Kuhn--Tucker conditions and a Fischer--Burmeister function. Unit-free
   transformations are used to keep network outputs in feasible or numerically
   stable ranges.

7. **Simulation and stochastic optimization**

   Section 3, Algorithm 1 and equations (17)--(19): sample the relevant state
   region, evaluate the expectation objective, differentiate the minibatch
   objective, update network parameters with SGD/ADAM, and assess accuracy on a
   fresh sample.

8. **Ergodic-set concentration and scalability**

   Section 3.2 and Section 5: simulation concentrates training points where the
   solution lives. The Krusell--Smith example studies large state vectors,
   redundant variables, and reduced representations.

9. **Accuracy and limitations**

   Section 6 and Section 7: indirect residual checks are used because exact
   solutions are generally unavailable. The paper explicitly leaves convergence
   guarantees, approximation-family choice, variance reduction, alternative
   optimizers, and online-learning variants open.

## Local Extension Boundary

The local `dsge_hmc` target begins from item 4 and adds a parameter-indexed
solution map, perturbation warm starts, structural output contracts, and
derivative-oriented penalties. Those are not part of the canonical study copy;
they belong in the extension map and must be evaluated against the downstream
filter/HMC target.

