function ds = dynamic_set_auxiliary_series(ds, params)
%
% Status : Computes Auxiliary variables of the dynamic model and returns a dseries
%
% Warning : this file is generated automatically by Dynare
%           from model file (.mod)

ds.AUX_ENDO_LAG_52_1=ds.eps_qe_b_GDP(-1);
ds.AUX_ENDO_LAG_54_1=ds.eps_qe_k_GDP(-1);
ds.AUX_EXO_LAG_91_0=ds.e_p;
ds.AUX_EXO_LAG_92_0=ds.e_w;
end
