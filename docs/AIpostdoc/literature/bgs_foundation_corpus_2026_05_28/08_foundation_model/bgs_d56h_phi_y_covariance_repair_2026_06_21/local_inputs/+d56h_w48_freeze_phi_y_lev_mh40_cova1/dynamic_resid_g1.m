function [residual, g1] = dynamic_resid_g1(T, y, x, params, steady_state, it_, T_flag)
% function [residual, g1] = dynamic_resid_g1(T, y, x, params, steady_state, it_, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d56h_w48_freeze_phi_y_lev_mh40_cova1.dynamic_g1_tt(T, y, x, params, steady_state, it_);
    end
    residual = d56h_w48_freeze_phi_y_lev_mh40_cova1.dynamic_resid(T, y, x, params, steady_state, it_, false);
    g1       = d56h_w48_freeze_phi_y_lev_mh40_cova1.dynamic_g1(T, y, x, params, steady_state, it_, false);

end
