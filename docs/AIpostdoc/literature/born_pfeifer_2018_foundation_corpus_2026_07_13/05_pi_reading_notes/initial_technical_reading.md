# PI-Style Technical Reading Note

Date: 2026-07-13

Status: `TABLE2_MECHANISM_READ_AND_RECONSTRUCTED_COMPOSITE_DEFINITION_CONFLICT_OPEN`

## Objects Read Together

- Dynare Working Paper 51, Sections 1-5 and Appendices A-C;
- Cambridge supplement, especially the EHL/SGU derivations and welfare
  Appendix D;
- 2025 corrigendum, equations (5.6) and (5.6') and Tables 4-6;
- Gali (2015), Chapter 6, especially equations (18), (20), and (36);
- Erceg-Henderson-Levin IFDP 640, Schmitt-Grohe-Uribe NBER W12740 and ECB
  WP612, and Sbordone (2006) IJCB;
- dedicated `wage_pc` mapping code;
- current and historical/pre-fix welfare model files and efficient runner.

The final published main-article PDF was not captured. A file initially named
`born_pfeifer_2018_published_article.pdf` is an HTML access page and is not
treated as a paper PDF.

## Model, Timing, And Insurance

The paper compares Calvo wage setting, where only a fraction of wage setters
can reset each period, with Rotemberg quadratic wage adjustment costs. It does
not claim global nonlinear equivalence. It matches the slopes of the two wage
Phillips curves at first order to map Calvo non-adjustment probability
`theta_w` into Rotemberg cost `phi_w`.

The EHL setup has differentiated labor suppliers and idiosyncratic marginal
rates of substitution under complete-market insurance. The SGU setup places
wage setting at a labor-union/representative-family layer with homogeneous
household labor. The EHL Calvo slope therefore contains the extra denominator
factor `1 + epsilon_w * epsilon_mrs`; the SGU slope does not. Labor taxation
and the wage-bill share of the adjustment-cost base enter the Rotemberg slope.

The imported source roles are bounded. EHL supplies the differentiated-labor
and staggered-contract foundation. SGU W12740 directly compares the two wage
setups and shows why equal first-order dynamics require slope-consistent,
setup-specific Calvo calibration. SGU WP612 supplies the representative-family
and labor-union structure. Sbordone supplies an independently inspected
EHL-style wage-reset and wage-inflation recursion. None replaces the
Born-Pfeifer derivation used for Table 2.

## Table 2 Equations And Result

- Paper (2.14): EHL Calvo wage Phillips curve.
- Paper (2.20): Rotemberg wage Phillips curve.
- Paper (2.21): adjustment-cost-base share with/without fixed costs.
- Paper (2.22): first-order slope equality.
- Paper (2.23): implied EHL Rotemberg parameter.
- Paper (3.5): SGU Calvo wage Phillips curve.
- Paper (3.7): implied SGU Rotemberg parameter.

The dedicated code implements the same structure. Its `Calvo_slope` divides
by `1 + EHL_dummy*epsilon_w*MRS_elasticity`, and its `phi_Rotemberg` multiplies
by that factor. The independent Python implementation reproduces all 28 Table
2 cells at printed two-decimal precision. Its maximum Calvo-versus-Rotemberg
slope residual is `1.734723475976807e-18`.

The Table 2 note prints `alpha=0.3`, while the declared labor share `2/3`, the
dedicated code, and all printed cells use `alpha=1/3`. Literal `alpha=0.3`
gives baseline `64.43` and `773.13`, not `61.36` and `736.31`. This identifies
the numerical branch but does not prove author intent or a final typo verdict.

## Welfare And Composite-Definition Branch

The welfare code uses a nonlinear Gali Chapter 6 model, Calvo price setting,
EHL/SGU wage variants, Calvo/Rotemberg wage setting, efficient/inefficient
steady states, strict/flexible targeting, and technology/demand shocks. It
solves at order 2 and computes conditional and unconditional
consumption-equivalent welfare.

The full efficient runner invokes 24 non-Ramsey combinations: four wage blocks
times three targets times strict/flexible rules. No retrieved model or runner
has been executed.

The corrigendum says the paper used same-slope composite weights and that the
historical code switched them. Static code inspection verifies that the current
file matches the corrigendum and the historical/pre-fix file contains the
other exponent order. That alignment is real but is not a correctness proof.

Direct inspection of Gali equations (18), (20), and (36) exposes a definition
conflict. Gali weights price inflation by `lambda_w/(lambda_p+lambda_w)` and
wage inflation by `lambda_p/(lambda_p+lambda_w)`. These cross-weights cancel
the signed real-wage-gap terms. The corrigendum/current same-slope weights do
not; their normalized residual is `lambda_p-lambda_w`. Under the pinned
calibration this residual is `0.017805851063829793`.

Therefore the labels `correct` and `erroneous` are scientifically premature
unless qualified as statements made by a particular source. The next runtime
must compare both definitions rather than assume one is the truth.

## Default Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| `theta_w=0.75` | WP51 Table 2 and code | duration convention reversed | four-quarter duration check | reviewed Table 2 baseline |
| `beta=0.99` | WP51/code | frequency mismatch | printed-cell reconstruction | baseline |
| `tau_n=0.21` | WP51 numerical section | tax wedge sign reversed | monotonicity and limit test | reviewed mapping baseline; not re-estimated |
| `alpha=1/3` | labor share, code, printed cells | paper note read literally | explicit `0.3` branch | reconstructed-table baseline |
| fixed costs present | WP51 eq. (2.21) and Table 2 | wrong wage-bill denominator | both branches tested | reviewed mapping baseline |
| `lambda_w=0.003652482269504` | welfare code | inherited magic constant | independent EHL slope | derived match within `4.54e-16` |
| Gali cross-weights | Gali eqs. (18), (20), (36) | signs or slopes transcribed incorrectly | cancellation coefficient | mathematical comparator |
| same-slope weights | corrigendum/current code | source agreement promoted to correctness | nonzero residual check | source comparator |
| order 2, shock SD `0.01`, tolerance `1e-8`, cap `1000` | welfare code | solver/version artifact misread as science | one-case runtime preflight | unreviewed runtime defaults |

## Next Diagnostics

1. Independently review the Table 2 and composite-definition derivations.
2. Freeze a 16-case two-definition Table 4 graph plus price/wage invariants.
3. Only after explicit Tier C approval, run one composite case per definition
   and classify determinacy, finite moments, solver success, and cell mapping
   before expanding the graph.

## What Is Not Concluded

The evidence does not show which equation is printed in the inaccessible
published article beyond the corrigendum's report, that the corrigendum is
wrong, that either welfare branch runs locally, that corrected tables are
valid, or that Calvo and Rotemberg are equivalent beyond the paper's
first-order slope contract.

