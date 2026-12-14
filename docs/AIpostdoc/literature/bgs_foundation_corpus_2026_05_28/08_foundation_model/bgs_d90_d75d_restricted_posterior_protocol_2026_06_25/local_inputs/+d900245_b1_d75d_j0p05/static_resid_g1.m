function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
% function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d900245_b1_d75d_j0p05.static_g1_tt(T, y, x, params);
    end
    residual = d900245_b1_d75d_j0p05.static_resid(T, y, x, params, false);
    g1       = d900245_b1_d75d_j0p05.static_g1(T, y, x, params, false);

end
