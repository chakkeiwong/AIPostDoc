# D311 Phase Result: Appendix I/J/K Bounded Curvature Feasibility

Date: 2026-07-02

Verdict: `D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_PASS`

D311 starts from the D310 improved candidate vectors and runs symmetric
one-dimensional finite-difference curvature checks. This is a feasibility
screen for a later covariance or posterior frontier. It is not a posterior mode
or Hessian certificate.

## Seed Results

- `appendix_i_endogenous_qe_source_seed`: `curvature_feasible_candidate`, finite curvature `56/56`, negative `50`, positive `6`, near-flat `0`, worst positive `rho_w:4283.1725;rho_g:1491.4235;rho_u:1207.7758;rho_z:613.00742;rho_lk:36.317695;pac:0.48162235`.
- `appendix_j_strict_1983q1_2008q2`: `curvature_feasible_candidate`, finite curvature `45/45`, negative `38`, positive `7`, near-flat `0`, worst positive `rho_w:5438.0072;phi_pi:1432.5502;rho_z:1301.8285;rho_g:993.72928;i_w:122.58074;sig_l:2.7341781;pac:1.886043`.
- `appendix_j_strict_1983q1_2008q3`: `curvature_feasible_candidate`, finite curvature `44/45`, negative `38`, positive `6`, near-flat `0`, worst positive `rho_w:5314.581;phi_pi:1764.799;rho_z:1749.9608;rho_g:1163.3791;i_w:137.71701;pac:1.8601248`.
- `appendix_k_extended_1983q1_2019q4`: `curvature_feasible_candidate`, finite curvature `54/54`, negative `48`, positive `6`, near-flat `0`, worst positive `rho_w:8202.2945;rho_z:2504.225;rho_g:2332.1961;rho_u:774.08195;i_w:79.082367;pac:4.20459`.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | curvature_feasible_candidate | base=-12114.492526840293 recorded=-12114.492526840293 residual_abs=0.0 finite=56/56 negative=50 positive=6 near_flat=0 worst_positive=rho_w:4283.1725;rho_g:1491.4235;rho_u:1207.7758;rho_z:613.00742;rho_lk:36.317695;pac:0.48162235 | can nominate a later explicitly planned covariance/posterior frontier | diagonal curvature diagnostic only; not certified mode, Hessian, covariance, posterior, table, or figure replication |
| appendix_j_strict_1983q1_2008q2 | curvature_feasible_candidate | base=-4439.390684638262 recorded=-4439.390684638262 residual_abs=0.0 finite=45/45 negative=38 positive=7 near_flat=0 worst_positive=rho_w:5438.0072;phi_pi:1432.5502;rho_z:1301.8285;rho_g:993.72928;i_w:122.58074;sig_l:2.7341781;pac:1.886043 | can nominate a later explicitly planned covariance/posterior frontier | diagonal curvature diagnostic only; not certified mode, Hessian, covariance, posterior, table, or figure replication |
| appendix_j_strict_1983q1_2008q3 | curvature_feasible_candidate | base=-4451.080205460714 recorded=-4451.080205460714 residual_abs=0.0 finite=44/45 negative=38 positive=6 near_flat=0 worst_positive=rho_w:5314.581;phi_pi:1764.799;rho_z:1749.9608;rho_g:1163.3791;i_w:137.71701;pac:1.8601248 | can nominate a later explicitly planned covariance/posterior frontier | diagonal curvature diagnostic only; not certified mode, Hessian, covariance, posterior, table, or figure replication |
| appendix_k_extended_1983q1_2019q4 | curvature_feasible_candidate | base=-14914.882354999338 recorded=-14914.882354999338 residual_abs=0.0 finite=54/54 negative=48 positive=6 near_flat=0 worst_positive=rho_w:8202.2945;rho_z:2504.225;rho_g:2332.1961;rho_u:774.08195;i_w:79.082367;pac:4.20459 | can nominate a later explicitly planned covariance/posterior frontier | diagonal curvature diagnostic only; not certified mode, Hessian, covariance, posterior, table, or figure replication |

The strongest permissible conclusion is mechanical: some candidates may be
finite and locally mode-like enough to justify a next bounded covariance or
posterior plan, while others must return to candidate-improvement or
stationarity diagnostics. No Appendix I/J/K table, figure, sampler, or
posterior replication is produced here.
