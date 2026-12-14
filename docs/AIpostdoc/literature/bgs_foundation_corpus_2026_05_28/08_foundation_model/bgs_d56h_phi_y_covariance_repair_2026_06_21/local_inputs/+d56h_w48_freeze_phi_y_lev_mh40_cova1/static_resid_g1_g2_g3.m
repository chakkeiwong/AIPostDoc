function [residual, g1, g2, g3] = static_resid_g1_g2_g3(T, y, x, params, T_flag)
% function [residual, g1, g2, g3] = static_resid_g1_g2_g3(T, y, x, params, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d56h_w48_freeze_phi_y_lev_mh40_cova1.static_g3_tt(T, y, x, params);
    end
    [residual, g1, g2] = d56h_w48_freeze_phi_y_lev_mh40_cova1.static_resid_g1_g2(T, y, x, params, false);
    g3       = d56h_w48_freeze_phi_y_lev_mh40_cova1.static_g3(T, y, x, params, false);

end
