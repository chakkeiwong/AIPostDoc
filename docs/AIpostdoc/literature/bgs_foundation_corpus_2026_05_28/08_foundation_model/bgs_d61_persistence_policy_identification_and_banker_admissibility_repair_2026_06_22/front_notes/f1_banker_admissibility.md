# F1 Banker Admissibility

D61 computed banker-chain margins from the BGS YAML calibration rows 191-204.

Main result:

- source calibration is comfortably admissible: `theta=0.95`,
  `theta_admissible_cap ~= 0.9835`, `OM_den ~= 0.0345`;
- D59F finite/PD base is admissible but nearly singular:
  `theta_admissible_cap ~= 0.95010`, `OM_den ~= 0.000109`;
- D60 active `theta` crosses the admissibility boundary:
  `theta ~= 0.9853`, cap `~= 0.97564`, negative `N_N`, negative `OM_den`.

Conclusion:

Active `theta` should not be rerun without an explicit admissible
parameterization or support decision. D61 did not make that scientific/default
choice.
