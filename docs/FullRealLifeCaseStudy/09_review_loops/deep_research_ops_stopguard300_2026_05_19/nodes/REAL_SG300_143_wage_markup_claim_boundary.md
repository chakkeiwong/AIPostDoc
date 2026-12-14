# REAL-SG300-143: Wage Markup Claim Boundary

Selected node: `CH-REAL-WAGE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-WAGE`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Real side and household bridge
Review target: `node_execution`

## Research Question

Which wage Phillips claims are admissible after the source/YAML coefficient decomposition?

## Admitted Claims

- C.68/YAML share a wage Phillips dynamic template with wage indexation and inflation terms.
- YAML `kappa_w` is the local wage-markup slope witness.
- The markup gap is `wh-w`, so wage setting depends on the efficient-wage/MRS candidate.

## Blocked Claims

- full primitive wage reset proof;
- final C.57 normalization;
- thesis-grade household-real wage bridge;
- implementation-ready `.mod`.

## Rejected Shortcut

The world `WAGE_TEMPLATE_MATCH_CLOSES_HOUSEHOLD_NORMALIZATION` is rejected. C.68 uses `wh`; it does
not decide whether the rendered C.57 `h*gamma` or YAML `h/gamma` world is finally correct.

## Next Child

Build a coupled wage-setting child that carries both C.68 reset-price derivation debt and C.57
efficient-wage normalization debt.
