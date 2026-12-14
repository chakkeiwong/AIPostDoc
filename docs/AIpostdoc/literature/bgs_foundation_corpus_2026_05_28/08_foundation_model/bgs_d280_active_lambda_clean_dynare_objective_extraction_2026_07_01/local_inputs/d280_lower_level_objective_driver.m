setenv('XDG_RUNTIME_DIR','/tmp/d280-active-lambda-clean-objective');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('d280_init_only.m');
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {};
  end
  M_.dname = 'd280_active_lambda_clean_objective';
  if ~exist([M_.dname filesep 'Output'], 'dir')
    if ~exist(M_.dname, 'dir')
      mkdir(M_.dname);
    end
    mkdir(M_.dname, 'Output');
  end
  if options_.occbin.likelihood.status && options_.occbin.likelihood.inversion_filter
    objective_function = str2func('occbin.IVF_posterior');
  else
    objective_function = str2func('dsge_likelihood');
  end
  [dataset_, dataset_info, xparam1, hh, M_, options_, oo_, estim_params_, bayestopt_, bounds] = dynare_estimation_init(var_list_, M_.dname, [], M_, options_, oo_, estim_params_, bayestopt_);
  M_.sigma_e_is_diagonal = true;
  if estim_params_.ncx || any(nnz(tril(M_.Correlation_matrix,-1))) || isfield(estim_params_, 'calibrated_covariances')
    M_.sigma_e_is_diagonal = false;
  end
  M_ = set_all_parameters(xparam1, estim_params_, M_);
  oo_ = initial_estimation_checks(objective_function, xparam1, dataset_, dataset_info, M_, estim_params_, options_, bayestopt_, bounds, oo_);
  [fval, info] = feval(objective_function, xparam1, dataset_, dataset_info, options_, M_, estim_params_, bayestopt_, bounds, oo_);
  direct_logpost = -fval;
  prior_logdensity = evaluate_prior(xparam1, M_, estim_params_, oo_, options_, bayestopt_);
  direct_likelihood = direct_logpost - prior_logdensity;
  eval_likelihood = NaN;
  eval_posterior = NaN;
  eval_status = 'not_run';
  try
    [eval_likelihood, eval_params] = evaluate_likelihood(xparam1, M_, estim_params_, oo_, options_, bayestopt_);
    eval_posterior = evaluate_posterior_kernel(xparam1, M_, estim_params_, oo_, options_, bayestopt_);
    eval_status = 'ok';
  catch eval_err
    eval_status = ['error:' eval_err.message];
  end
  fprintf('D280_INIT_OK=1\n');
  fprintf('D280_XPARAM_LEN=%d\n', length(xparam1));
  fprintf('D280_INFO0=%g\n', info(1));
  fprintf('D280_DIRECT_FVAL=%.15g\n', fval);
  fprintf('D280_DIRECT_LOGPOST=%.15g\n', direct_logpost);
  fprintf('D280_PRIOR_LOGDENSITY=%.15g\n', prior_logdensity);
  fprintf('D280_DIRECT_LOGLIK=%.15g\n', direct_likelihood);
  fprintf('D280_EVAL_STATUS=%s\n', eval_status);
  fprintf('D280_EVAL_LOGLIK=%.15g\n', eval_likelihood);
  fprintf('D280_EVAL_LOGPOST=%.15g\n', eval_posterior);
  save('-mat', 'd280_lower_level_objective_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'dataset_', 'dataset_info', 'xparam1', 'bounds', 'fval', 'info', 'direct_logpost', 'prior_logdensity', 'direct_likelihood', 'eval_likelihood', 'eval_posterior', 'eval_status');
catch err
  fprintf('D280_INIT_OK=0\n');
  fprintf('D280_ERROR=%s\n', err.message);
  exit(17);
end
disp('D280_AFTER_LOWER_LEVEL_MARKER');
