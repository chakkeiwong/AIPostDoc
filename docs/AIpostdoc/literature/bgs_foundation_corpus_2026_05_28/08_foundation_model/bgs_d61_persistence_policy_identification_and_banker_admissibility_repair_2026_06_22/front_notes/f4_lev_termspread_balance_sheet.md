# F4 LEV / Term Spread / Balance Sheet

D60 established that source banker calibration is finite while D59F was near
the banker SDF singularity. D61 then retested active `LEV` under source policy
and persistence support.

Results:

- source `phi_y` support: full `rho_w` row;
- source `rho_w` support: full `rho_z` row;
- joint source `rho_z/rho_w` support: full `zeta_w` row.

The D61-C active-LEV mode is banker-admissible and has `LEV ~= 2.052`, close
to the source scale, but covariance still fails through wage stickiness.

Conclusion:

`LEV` is not solved. It is now a wage-block boundary problem, not a term-spread
or raw banker-chain singularity problem.
