# Source-Grounded Notation And Default Map

Date: 2026-07-13

Status: `TABLE2_AND_COMPOSITE_DEFINITION_SCOPE_ACCEPTED_RUNTIME_DEFAULTS_OPEN`

## Stable Notation Rows

| notation_id | Symbol | Meaning | Source | Code name | Status |
| --- | --- | --- | --- | --- | --- |
| `BP-N-001` | `beta` | quarterly discount factor | WP51 eqs. (2.14), (2.22)-(2.23) | `betta`/`beta` | exact |
| `BP-N-002` | `theta_w` | Calvo wage non-adjustment probability | WP51 Sections 2, 4 | `theta_w` | exact |
| `BP-N-003` | `phi_w` | Rotemberg wage-adjustment cost | WP51 eqs. (2.15), (2.23), (3.7) | `phi_w` | exact |
| `BP-N-004` | `epsilon_w` | elasticity across labor varieties | WP51 Sections 2-4 | `epsilon_w` | exact |
| `BP-N-005` | `epsilon_p` | elasticity across goods varieties | WP51 eq. (2.21) | `epsilon_p` | exact |
| `BP-N-006` | `epsilon_mrs` | total elasticity of idiosyncratic MRS | WP51 eqs. (2.14), (2.23) | `MRS_elasticity` | exact mapping |
| `BP-N-007` | `tau_n` | steady-state labor income tax | WP51 eqs. (2.20), (2.23) | `tau_n` | exact sign tested |
| `BP-N-008` | `alpha` | capital share; labor share `1-alpha` | WP51 eq. (2.21), Table 2 | `alpha` | label conflict logged |
| `BP-N-009` | `aleph` | wage bill divided by adjustment-cost base | WP51 eq. (2.21) | `wage_share` | exact branches |
| `BP-N-010` | `lambda_p` | positive price-PC slope | Gali eq. (18) | `lambda_p` | exact formula |
| `BP-N-011` | `lambda_w` | positive wage-PC slope | Gali eq. (20); welfare code | `lambda_w` | independently derived |
| `BP-N-012` | `pi_p` | log price inflation | Gali Chapter 6 | `pi_p`, gross `Pi` | log/gross transform |
| `BP-N-013` | `pi_w` | log wage inflation | Gali Chapter 6 | `pi_w`, gross `Pi_w` | log/gross transform |
| `BP-N-014` | `y_gap` | output gap from flexible price/wage allocation | Gali Chapter 6 | `y_gap` | exact concept |
| `BP-N-015` | `w_gap` | real wage minus natural real wage | Gali eq. (21) context | `w_gap` | exact concept |
| `BP-N-016` | `pi_gali` | cross-weight composite inflation | Gali eq. (36) definition | historical/pre-fix expression | source comparator |
| `BP-N-017` | `pi_same` | same-slope composite inflation | corrigendum eq. (5.6) | current expression | source comparator |
| `BP-N-018` | `lambda_unc` | unconditional consumption-equivalent welfare | supplement Appendix D | `values_technology`, `values_demand` row | runtime pending |
| `BP-N-019` | `lambda_cond` | conditional consumption-equivalent welfare | supplement Appendix D | same output arrays | runtime pending |

## Default And Assumption Ledger

| default_id | Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- | --- |
| `BP-D-001` | `theta_w=0.75` | WP51 Table 2/code | four-quarter expected duration | probability convention reversed | duration identity | reviewed baseline |
| `BP-D-002` | `beta=0.99` | WP51 Table 2/code | quarterly mapping benchmark | annual/quarterly mismatch | printed-cell reconstruction | baseline |
| `BP-D-003` | `tau_n=0.21` | WP51 Section 4/code | stated mean effective labor tax | wedge sign or empirical construction wrong | monotonicity and limit tests | mapping baseline; empirical value not re-estimated |
| `BP-D-004` | `epsilon_w=epsilon_p=11` | WP51 Table 2/code | printed baseline | masks fixed-cost subscript ambiguity | unequal-elasticity unit branch | reviewed baseline |
| `BP-D-005` | `alpha=1/3` | code, labor share `2/3`, printed cells | only branch reproducing Table 2 | paper's `0.3` intended literally | explicit literal branch | reconstructed-table baseline, not author-intent claim |
| `BP-D-006` | fixed costs present | WP51 Table 2/eq. (2.21) | zero-profit baseline | wrong adjustment-cost base | both branches | reviewed baseline |
| `BP-D-007` | `epsilon_mrs=1` | WP51 Table 2/code | printed EHL baseline | cross-model transfer misread as truth | EHL/SGU ratio ladder | baseline |
| `BP-D-008` | `lambda_w` code constant | current welfare code | pins Calvo/Rotemberg comparison at one WPC slope | inherited magic constant | independent slope derivation | reviewed derived match |
| `BP-D-009` | Gali cross-weights | Gali eqs. (18), (20), (36) | exact wage-gap cancellation | equation signs copied wrong | coefficient residual | mathematical comparator |
| `BP-D-010` | same-slope weights | corrigendum/current code | required published-correction branch | source agreement mislabeled correctness | coefficient residual | source comparator only |
| `BP-D-011` | order 2 | welfare code | required by welfare implementation | solver/version artifacts | one-case preflight | runtime hypothesis |
| `BP-D-012` | shock SD `0.01` | welfare code | inherited Table 4 setup | scale affects nonlinear welfare | preflight and source-cell mapping | runtime hypothesis |
| `BP-D-013` | solver tolerance `1e-8`, cap `1000` | welfare helper code | implementation convenience | false convergence or version sensitivity | convergence diagnostics | convenience choice |

No runtime default is promoted by the static reconstruction. The future
runtime plan must preserve the two target definitions and classify solver
defaults before interpreting welfare cells.

