# REAL-DEEP-14 Packet: Utilization-MPK Inversion Certificate

Date: 2026-05-19
Operation id: `OP-077`
Primary node: `REAL-DEEP-01`
Selected node: `CH-REAL-UTILIZATION-MPK-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation isolates the utilization/MPK relation in paper C.64 and YAML. The paper states a
linear relation between utilization and marginal product of capital; YAML writes the inverse form.
This packet certifies the inverse algebra and records the remaining primitive boundary.

## Source Witnesses

- Paper C.64:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2276-2282`.
- YAML utilization and MPK lines:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:16-19`.

## Certified Inverse Form

YAML writes:

```text
mpk = psi/(1-psi)*cap.
```

The inverse local candidate is:

```text
cap = (1-psi)/psi * mpk.
```

MathDevMCP certified:

```text
psi/(1-psi)*((1-psi)/psi*mpk) = mpk.
```

Backend: `sympy`.
Status: `equivalent`.

## Boundary

This certificate proves only the local inverse algebra of the linear relation. It does not derive:

- the utilization adjustment-cost primitive;
- the parameter-domain restrictions on `psi`;
- the level normalization for utilization;
- the full return-on-capital equation C.62.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| YAML utilization equation is unmapped to paper C.64 | `rejected` |
| inverse utilization/MPK form | `proved_algebraically` |
| utilization primitive adjustment-cost derivation | `blocked` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
utilization_mpk_inverse_certified_primitive_cost_still_blocked
```

The chapter gains a local proposition connecting C.64 to the YAML variable convention.
