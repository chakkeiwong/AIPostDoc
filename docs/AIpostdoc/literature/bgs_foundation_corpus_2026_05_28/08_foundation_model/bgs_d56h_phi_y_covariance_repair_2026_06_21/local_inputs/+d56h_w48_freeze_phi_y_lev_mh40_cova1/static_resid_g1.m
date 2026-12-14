function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
% function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d56h_w48_freeze_phi_y_lev_mh40_cova1.static_g1_tt(T, y, x, params);
    end
    residual = d56h_w48_freeze_phi_y_lev_mh40_cova1.static_resid(T, y, x, params, false);
    g1       = d56h_w48_freeze_phi_y_lev_mh40_cova1.static_g1(T, y, x, params, false);

end
