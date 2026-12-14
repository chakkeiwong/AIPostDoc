function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
% function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d72_d63_likinit1_nomcmc.static_g1_tt(T, y, x, params);
    end
    residual = d72_d63_likinit1_nomcmc.static_resid(T, y, x, params, false);
    g1       = d72_d63_likinit1_nomcmc.static_g1(T, y, x, params, false);

end
