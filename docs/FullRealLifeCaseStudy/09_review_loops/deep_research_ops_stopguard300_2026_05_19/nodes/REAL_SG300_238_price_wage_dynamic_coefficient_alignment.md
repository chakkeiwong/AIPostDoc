# REAL-SG300-238: Price/Wage Dynamic Coefficient Alignment

Date: 2026-05-20
Operation id: `OP-238`
Selected node: `CH-REAL-CHAPTER-INTEGRATION-04`
Primary node: `REAL-SG300-CHAPTER`
Operation type: `primitive_derivation_operation`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What dynamic coefficient alignment is documentable for C.67 and C.68?

## Alignment

Price Phillips C.67:

- forward inflation coefficient: `betabar*gamma/(1+betabar*gamma*i_p)`;
- lag inflation coefficient: `i_p/(1+betabar*gamma*i_p)`;
- marginal cost slope: `kappa/(1+betabar*gamma*i_p)`.

Wage Phillips C.68:

- lag wage coefficient: `1/(1+betabar*gamma)`;
- future wage coefficient: `betabar*gamma/(1+betabar*gamma)`;
- inflation indexation terms follow the rendered/YAML pattern;
- markup gap slope: `kappa_w`.

## Claim Delta

Both Phillips curves are admitted as coefficient-shape candidates. Primitive reset-objective proofs
remain blocked.
