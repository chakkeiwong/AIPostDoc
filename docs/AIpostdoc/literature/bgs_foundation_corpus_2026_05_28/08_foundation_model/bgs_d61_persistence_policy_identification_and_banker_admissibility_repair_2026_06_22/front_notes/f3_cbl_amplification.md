# F3 CBL Amplification

D61 tested active `lamb_cbl` under source banker and source policy/persistence
support.

Results:

- D61-A: active `lamb_cbl` with source banker and source `phi_y` fails through
  full `rho_w`;
- D61-B: adding source `rho_w` moves the failure to full `rho_z`;
- D61-C: adding source `rho_z` moves the failure to full `zeta_w`.

Conclusion:

`lamb_cbl` is not currently an independent CBL-row blocker. Its remaining
failure is coupled to the wage/persistence block. Further runtime should first
inspect the wage Phillips/wage stickiness source and prior structure.
