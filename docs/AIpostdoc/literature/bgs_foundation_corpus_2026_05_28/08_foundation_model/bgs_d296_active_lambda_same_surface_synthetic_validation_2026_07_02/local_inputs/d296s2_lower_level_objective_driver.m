setenv('XDG_RUNTIME_DIR','/tmp/d296-d296s2-lower-level');
addpath('/usr/lib/dynare/matlab');
dynare_config();
warning('off', 'Octave:shadowed-function');
try
  run('d296s2_init_only.m');
  global M_ options_ oo_ estim_params_ bayestopt_ dataset_ dataset_info
  if ~exist('var_list_', 'var')
    var_list_ = {};
  end
  M_.dname = 'd296_d296s2_lower_level';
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
  fprintf('D296_LABEL=d296s2\n');
  fprintf('D296_LOWER_INIT_OK=1\n');
  fprintf('D296_XPARAM_LEN=%d\n', length(xparam1));
  fprintf('D296_INFO0=%g\n', info(1));
  fprintf('D296_DIRECT_FVAL=%.15g\n', fval);
  fprintf('D296_DIRECT_LOGPOST=%.15g\n', direct_logpost);
  fprintf('D296_PRIOR_LOGDENSITY=%.15g\n', prior_logdensity);
  fprintf('D296_DIRECT_LOGLIK=%.15g\n', direct_likelihood);
  save('-mat', 'd296_d296s2_lower_level_workspace.mat', 'M_', 'options_', 'oo_', 'estim_params_', 'bayestopt_', 'dataset_', 'dataset_info', 'xparam1', 'bounds', 'fval', 'info', 'direct_logpost', 'prior_logdensity', 'direct_likelihood');
catch err
  fprintf('D296_LABEL=d296s2\n');
  fprintf('D296_LOWER_INIT_OK=0\n');
  fprintf('D296_ERROR=%s\n', err.message);
  exit(17);
end
disp('D296_AFTER_LOWER_LEVEL_MARKER');
