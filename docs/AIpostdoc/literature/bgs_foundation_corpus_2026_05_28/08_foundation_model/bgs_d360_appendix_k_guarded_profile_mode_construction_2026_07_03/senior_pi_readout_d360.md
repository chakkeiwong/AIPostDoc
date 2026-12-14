# Senior-PI Readout: D360 Appendix K Guarded Profile Mode Construction

D360 verdict: `D360_APPENDIX_K_GUARDED_PROFILE_MODE_CONSTRUCTION_PARTIAL`.

Route: `appendix_k_unfinished_pre_mode_construction`. Evidence: final_lprob=-616.218936115771 gain=551.9771958924688 finite=101/102 improve_rate=0.31683168316831684 best_gain=0.2792196076467235 top=45:pac:minus:0.27921961;24:rho_lk:plus:0.14287238;7:alpha:minus:0.14004749;23:rho_u:minus:0.09201736;3:h:plus:0.091776059;31:mu_w:plus:0.068568301;46:LEV:plus:0.061368464;9:zeta_w:minus:0.041499502;10:Phi_p:plus:0.037969378;0:sig_c:minus:0.033003913;36:sig_i:plus:0.023220127;8:zeta_p:plus:0.021666718 guard=True:ok

Use this only as Appendix K pre-sampler evidence. It either nominates a
covariance/mode-certificate preflight if the cloud gate passed, or sharpens the
remaining Appendix K blocker if it did not.
