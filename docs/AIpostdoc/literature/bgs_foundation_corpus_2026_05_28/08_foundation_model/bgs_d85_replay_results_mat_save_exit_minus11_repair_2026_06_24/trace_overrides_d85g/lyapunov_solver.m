function P=lyapunov_solver(T,R,Q,DynareOptions)
D85G_trace(sprintf('LY ENTER fp=%d db=%d srs=%d T=%dx%d R=%dx%d Q=%dx%d', DynareOptions.lyapunov_fp, DynareOptions.lyapunov_db, DynareOptions.lyapunov_srs, rows(T), columns(T), rows(R), columns(R), rows(Q), columns(Q)));
if DynareOptions.lyapunov_fp
    D85G_trace('LY BRANCH fixed_point');
    P = lyapunov_symm(T,R*Q*R',DynareOptions.lyapunov_fixed_point_tol,DynareOptions.qz_criterium,DynareOptions.lyapunov_complex_threshold, 3, DynareOptions.debug);
elseif DynareOptions.lyapunov_db
    D85G_trace('LY BRANCH doubling');
    [P, errorflag] = disclyap_fast(T,R*Q*R',DynareOptions.lyapunov_doubling_tol);
    D85G_trace(sprintf('LY AFTER disclyap_fast errorflag=%d', errorflag));
    if errorflag
        D85G_trace('LY FALLBACK schur_after_doubling_error');
        P = lyapunov_symm(T,R*Q*R',DynareOptions.lyapunov_fixed_point_tol,DynareOptions.qz_criterium,DynareOptions.lyapunov_complex_threshold, [], DynareOptions.debug);
    end
elseif DynareOptions.lyapunov_srs
    D85G_trace('LY BRANCH square_root');
    if isoctave
        if ~user_has_octave_forge_package('control')
            D85G_trace('LY SRS missing_octave_control_package');
            error('lyapunov=square_root_solver not available; you must install the control package from Octave Forge')
        end
    else
        if ~user_has_matlab_license('control_toolbox')
            D85G_trace('LY SRS missing_matlab_control_toolbox');
            error('lyapunov=square_root_solver not available; you must install the control system toolbox')
        end
    end
    chol_Q = R*chol(Q,'lower');
    R_P = dlyapchol(T,chol_Q);
    P = R_P' * R_P;
else
    D85G_trace('LY BRANCH default_schur');
    P = lyapunov_symm(T,R*Q*R',DynareOptions.lyapunov_fixed_point_tol,DynareOptions.qz_criterium,DynareOptions.lyapunov_complex_threshold, [], DynareOptions.debug);
end
resid = P - T*P*T' - R*Q*R';
D85G_trace(sprintf('LY EXIT P=%dx%d resid_inf=%.17g finite=%d/%d', rows(P), columns(P), norm(resid, Inf), sum(isfinite(P(:))), numel(P)));
end
