function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
% function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d73_d64_likinit4_shocks_calibrated_H.static_g1_tt(T, y, x, params);
    end
    residual = d73_d64_likinit4_shocks_calibrated_H.static_resid(T, y, x, params, false);
    g1       = d73_d64_likinit4_shocks_calibrated_H.static_g1(T, y, x, params, false);

end
