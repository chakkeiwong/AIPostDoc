function [residual, g1, g2, g3] = dynamic_resid_g1_g2_g3(T, y, x, params, steady_state, it_, T_flag)
% function [residual, g1, g2, g3] = dynamic_resid_g1_g2_g3(T, y, x, params, steady_state, it_, T_flag)
%
% Wrapper function automatically created by Dynare
%

    if T_flag
        T = d75b_d63_lcbl_fixed0149.dynamic_g3_tt(T, y, x, params, steady_state, it_);
    end
    [residual, g1, g2] = d75b_d63_lcbl_fixed0149.dynamic_resid_g1_g2(T, y, x, params, steady_state, it_, false);
    g3       = d75b_d63_lcbl_fixed0149.dynamic_g3(T, y, x, params, steady_state, it_, false);

end
