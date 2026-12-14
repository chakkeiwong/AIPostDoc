function [residual, g1, g2] = static_resid_g1_g2(T, y, x, params, T_flag)
% function [residual, g1, g2] = static_resid_g1_g2(T, y, x, params, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d72_d64_likinit3_nomcmc.static_g2_tt(T, y, x, params);
    end
    [residual, g1] = d72_d64_likinit3_nomcmc.static_resid_g1(T, y, x, params, false);
    g2       = d72_d64_likinit3_nomcmc.static_g2(T, y, x, params, false);

end
