function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
% function [residual, g1] = static_resid_g1(T, y, x, params, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d900320_b1grid2_d75d_j0p15.static_g1_tt(T, y, x, params);
    end
    residual = d900320_b1grid2_d75d_j0p15.static_resid(T, y, x, params, false);
    g1       = d900320_b1grid2_d75d_j0p15.static_g1(T, y, x, params, false);

end
