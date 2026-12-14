# Source Equation Inventory

| ID | Source location | Equation/claim | S1 use | Status |
| --- | --- | --- | --- | --- |
| FSW-E2 | FSW Sec. 4.1, Eq. (2), pp. 10-11 | sector production with capital, labor, and `Gamma[i,j]` material shares | defines supplier-by-user technology orientation | mapped |
| FSW-E3 | FSW Eq. (3), p. 11 | log productivity random walk | productivity innovation interpretation | mapped |
| FSW-E5 | FSW Eq. (5), p. 11 | industry resource constraint | distinguishes final demand, intermediate use, and investment | conceptual S2 obligation |
| FSW-E6 | FSW Eq. (6), p. 12 | `X_t = Phi X_{t-1} + Pi epsilon_t + Xi epsilon_{t-1}` | dynamic simulation interface | mapped |
| FSW-E7 | FSW Eq. (7), p. 12 | `epsilon_t = Lambda_s S_t + v_t` | common versus sectoral shocks | mapped |
| FSW-E8 | FSW Eq. (8), p. 12 | approximate-factor reduced form | empirical bridge | future S3 |
| FSW-E9 | FSW Eq. (9), pp. 12-13 | special case `Pi=(I-Gamma')^-1`, `Phi=Pi diag(alpha)`, `Xi=0` | exact S1 dynamic kernel | mapped and tested |
| FSW-E10 | FSW Eq. (10), p. 13 | structural filtering of observed output growth | future shock recovery | future S3 |
| AOT-E1 | AOT Sec. 2.1, Eq. (1), p. 6 | competitive Cobb-Douglas industry production | unit-cost and influence interpretation | mapped |
| AOT-E3 | AOT Sec. 2.2, Eq. (3), p. 8 | weighted supplier outdegree | diagnostics | mapped |
| AOT-E4 | AOT Sec. 3.1, Eq. (4), p. 9 | aggregate log value added `y=v'epsilon` | aggregate exposure | mapped |
| AOT-E5 | AOT Sec. 3.1, Eq. (5), p. 9 | influence vector from inverse network | exposure weights | mapped |
| CAR-P28 | Carvalho pp. 26-28 | production recipes, network, and weighted aggregate output | learner explanation and data mapping | mapped |
| CAR-P36 | Carvalho p. 36, note 11 | Bonacich centrality inverse | centrality diagnostic | mapped |

The S1 code also implements the standard quantity identity `x=A x+f` and the
fixed-primary-factor log unit-cost equation `p=-a+A' p`. These are local
derivations from the same supplier-by-user accounting convention and are labeled
static partial-equilibrium tools, not FSW equations.

