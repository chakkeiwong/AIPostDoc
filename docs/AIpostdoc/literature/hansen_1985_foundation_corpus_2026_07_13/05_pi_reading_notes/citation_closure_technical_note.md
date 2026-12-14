# Hansen Phase 02 Citation-Closure Technical Note

Date: 2026-07-13

Status: BOUNDED_DEPTH1_TECHNICAL_CLOSURE_COMPLETE_WITH_VERSION_CAVEATS

## Closure Contract

Only imported content material to the live question is in scope:

1. lottery convexification and aggregate labor preferences;
2. the 1982 quadratic approximation method;
3. the HP decomposition and quarterly smoothing penalty.

Citation counts and the remaining OpenAlex reference list are not evidence.

## Rogerson

Source ID: H85-FOUND-ROGERSON

Captured source: Rogerson (1988), *Indivisible labor, lotteries and
equilibrium*, DOI 10.1016/0304-3932(88)90042-6.

Hansen cites a 1984 unpublished manuscript. The captured journal publication
is a successor with the same title, not proven version-identical.

Technical findings from Sections 4 and 6:

- Adding lotteries makes work probability a continuous choice.
- With a continuum of agents, individual work lotteries aggregate without
  aggregate lottery risk under the maintained construction.
- Insurance and strict concavity equalize consumption across work outcomes.
- Equilibrium reduces to a representative problem with utility linear in
  aggregate employment, despite nonlinear individual preferences.
- Rogerson cautions that the static result is not itself a solution of Hansen's
  dynamic stochastic heterogeneous-agent problem.

Use in Hansen: supports the lottery/insurance mechanism and linear aggregate
labor term. It does not supply Hansen's dynamic solution or Table 1.

## Kydland And Prescott

Source ID: H85-METHOD-KP82

Captured source: Kydland and Prescott (1982), *Time to Build and Aggregate
Fluctuations*, DOI 10.2307/1913386, author-hosted PDF.

Targeted inspection covered the equilibrium formulation and printed pages
1353-1359, especially Section 4:

- The nonlinear problem is represented around a deterministic steady state.
- Utility and production are approximated quadratically using selected finite
  deviations z[j], including cross-direction evaluations.
- The approximation is tied to a neighborhood, not only derivatives at a
  zero-radius point.
- The approximate equilibrium becomes a linear-quadratic control problem with
  linear decision rules and a stochastic state transition.
- Kydland-Prescott report sensitivity to alternative approximation scales.

Method boundary: this supports Hansen's finite-neighborhood quadratic
approximation. It does not establish numerical identity with Dynare order=1.

## Hodrick And Prescott

Source ID: H85-FILTER-HP81

Captured source: Discussion Paper 451, May 1981, *Postwar U.S. Business
Cycles: An Empirical Investigation*. Metadata also identifies later 1997 DOI
10.2307/2953682. Hansen cites a 1980 working paper, so exact version identity
is not certified.

Targeted inspection of source PDF pages 3-8 confirms:

    y[t] = g[t] + c[t]

and the smoothing program

    minimize over g[1:T]:
      sum_t c[t]^2
      + LAMBDA * sum_(t=2 to T-1)
        ((g[t+1]-g[t]) - (g[t]-g[t-1]))^2.

The study copy motivates quarterly LAMBDA = 1600. Hansen footnote 18 states
an equivalent normalized objective and uses 1600.

Implementation boundary: the objective is closed, but endpoint handling and
software implementation remain Phase 03 checks. A command named
hp_filter=1600 is not proof of identical filtered samples.

## Closure Decision

| Branch | Technical status | Version status | Remaining impact |
| --- | --- | --- | --- |
| Rogerson lottery mechanism | inspected and sufficient | 1988 successor, not certified 1984 identity | no Phase 02 blocker |
| Kydland-Prescott approximation | method pages inspected and sufficient | 1982 paper identity stable | distinguish from Dynare |
| Hodrick-Prescott filter | objective and 1600 inspected and sufficient | 1981 study copy, not certified 1980 identity | endpoint check remains |

No depth-2 source is currently required. Reopen closure only if Phase 03
exposes a method ambiguity that changes the comparator or verdict.

