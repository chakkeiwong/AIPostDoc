# BANK-SG300-126: C.71/C.76 Certified Local Proof Refresh

Selected node: `CH-BANK-C71-REWRITE-PROOF-02`
Primary node: `BANK-SG300-C71-C76`
Operation type: `mathdev_proof_obligation_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

Can the prior local C.71 and C.76 banking propositions be refreshed in this run with explicit
machine-checkable algebra fragments, while preserving the global-admission boundary?

## Source Witnesses

| Witness | Role |
| --- | --- |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2040-2088` | primitive incentive constraint, value-function guess, and FOC objects C.27-C.33 |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2320-2378` | rendered C.69-C.77 financial-sector linearized block |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:50-68` | YAML banking implementation witness |
| `docs/FullRealLifeCaseStudy/10_final_latex/final_bgs_forensic_reconstruction_report.tex:188-416` | prior C.71/C.76 local propositions |

## In-Run Algebra Certificates

MathDevMCP `sympy` checks in this run certified:

1. C.71 capital-side grouping:

```text
KB*(LAMB_K*lamb_k - NU_K*nu_k) + (LAMB_K - NU_K)*KB*(q + kb)
= (LAMB_K-NU_K)*KB*(q+kb) - KB*NU_K*nu_k + KB*LAMB_K*lamb_k.
```

2. C.71 moved bond-side grouping:

```text
-(lamb_b - NU_B)*QB*BB*(qb + bb) + NU_B*QB*BB*nu_b
= QB*BB*((NU_B-lamb_b)*(qb+bb)+NU_B*nu_b).
```

3. C.76 asset-minus-deposit substitutions:

```text
RK*KB*x - R*KB*x = (RK-R)*KB*x
RB*QB*BB*x - R*QB*BB*x = (RB-R)*QB*BB*x
R*L/Y - RCBL*L/Y = (R-RCBL)*L/Y, assuming Y != 0.
```

## Claim Delta

This refresh strengthens the local proof record for C.71/C.76 because it re-certifies the coefficient
groupings that were previously admitted. It does not promote the whole banking block.

## Forbidden Claims

- no final corrected banking model;
- no source-level claim that C.75 or C.77 is resolved;
- no implementation-ready `.mod`;
- no production CBL/OBC/data readiness.

## Next Child

The next child is a global-admission boundary: identify exactly what prevents the local C.71/C.76
propositions from becoming a full banking chapter acceptance.
