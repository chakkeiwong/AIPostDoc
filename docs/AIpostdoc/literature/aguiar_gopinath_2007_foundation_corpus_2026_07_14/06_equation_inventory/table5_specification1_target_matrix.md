# Published Table 5 Specification 1 Target Matrix

Date: 2026-07-14

Selected candidate surface: Mexico, Table 5 panel A, specification 1, using
published-paper parameters and Cobb-Douglas preferences.

| Row | Paper value | Estimation role | Candidate runtime role | Pfeifer output label |
| --- | ---: | --- | --- | --- |
| `sigma(y)` | 2.40 | fitted in Table 4 column 1 | calibration check only, not validation | `sigma(y)` |
| `sigma(Delta y)` | 1.73 | not fitted | validation diagnostic | `sigma(delta y)` |
| `sigma(c)/sigma(y)` | 1.26 | fitted through `sigma(c)` jointly with `sigma(y)` | calibration check only, not validation | `sigma(c)/sigma(y)` |
| `sigma(I)/sigma(y)` | 2.60 | not fitted | validation diagnostic | `sigma(i)/sigma(y)` |
| `sigma(NX)/sigma(y)` | 0.71 | not fitted | validation diagnostic | `sigma(nx)/sigma(y)` |
| `rho(y)` | 0.78 | not fitted | validation diagnostic | `rho(y)` |
| `rho(Delta y)` | 0.13 | not fitted | validation diagnostic | `rho(delta y)` |
| `rho(y,NX)` | -0.66 | not fitted | validation diagnostic | `rho(y,nx)` |
| `rho(y,c)` | 0.94 | not fitted | validation diagnostic | `rho(y,c)` |
| `rho(y,I)` | 0.92 | not fitted | validation diagnostic | `rho(y,i)` |

The code prints two decimal places. Printed-cell agreement alone is not a
scientific pass because the implementation substitutes one finite simulation
for theoretical moments. A future contract must require numerical validity,
repeat/seed uncertainty, and transformation alignment before interpreting the
eight non-fitted rows.

Canada and Table 4 specifications 2-4 remain outside the first diagnostic.
The older Dynare `agtrend.mod` is also outside the target because it implements
the working-paper/GHH object, not the selected published-paper specification.

