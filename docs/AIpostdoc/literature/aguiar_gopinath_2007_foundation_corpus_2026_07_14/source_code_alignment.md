# Source-Code Alignment And Mismatch Record

Date: 2026-07-14

Status: `STATIC_PARTIAL_ALIGNMENT_RUNTIME_NOT_ASSESSED`

The detailed row map is in
`06_equation_inventory/aguiar_gopinath_2007_equation_inventory.md`. The primary
alignment is strong for the normalized production, shock, utility, resource,
debt-price, Euler, and capital-accumulation blocks. Beginning-of-period capital
and debt plus reconstruction with `G_{t-1}` match the paper's stated
information timing on static inspection.

Material differences and absences:

1. paper theoretical moments versus code 100,000-period simulated moments;
2. printed `beta=0.98` versus code `beta=1/1.02`;
3. no code for GMM estimation, standard errors, or J-test;
4. no empirical business-cycle or Solow-residual data;
5. no Figure 5 residual-autocovariance or Figure 6 Kalman-smoother pipeline;
6. historical `agmodel.mod` comparator unresolved; and
7. third-party rather than author provenance.

Accordingly, the defensible intake classification is `partial static model
alignment with a narrower, method-changed Table 5 comparator`. It is not exact
paper-code identity, executable readiness, or scientific validation.

