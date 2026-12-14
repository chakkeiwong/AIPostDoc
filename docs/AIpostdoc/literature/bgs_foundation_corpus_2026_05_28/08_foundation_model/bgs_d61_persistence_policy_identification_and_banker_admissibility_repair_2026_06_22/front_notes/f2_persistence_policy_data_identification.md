# F2 Persistence / Policy / Data Identification

D61 found that the inherited `phi_y` freeze near zero was source-misaligned.
BGS source calibration and prior center are `phi_y=0.125`.

Runtime ladder:

- source `phi_y` support moved active `LEV`, `lamb_cbl`, `pac`, and active
  `phi_y` failures to full `rho_w` rows;
- fixing source `rho_w=0.7` moved `LEV`, `lamb_cbl`, and active `phi_y` to
  full `rho_z` rows;
- fixing joint source `rho_z=0.7` and `rho_w=0.7` repaired active `phi_y` but
  moved `LEV` and `lamb_cbl` to a full `zeta_w` row.

Conclusion:

Active `phi_y` is repaired under source support. The remaining LEV/CBL problem
is a wage-block/support-identification problem, not a single persistence row
bug.
