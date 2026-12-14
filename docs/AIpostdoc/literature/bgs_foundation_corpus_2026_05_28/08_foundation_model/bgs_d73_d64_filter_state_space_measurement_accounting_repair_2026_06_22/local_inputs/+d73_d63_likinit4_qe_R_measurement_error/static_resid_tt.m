function T = static_resid_tt(T, y, x, params)
% function T = static_resid_tt(T, y, x, params)
%
% File created by Dynare Preprocessor from .mod file
%
% Inputs:
%   T         [#temp variables by 1]  double   vector of temporary terms to be filled by function
%   y         [M_.endo_nbr by 1]      double   vector of endogenous variables in declaration order
%   x         [M_.exo_nbr by 1]       double   vector of exogenous variables in declaration order
%   params    [M_.param_nbr by 1]     double   vector of parameter values in declaration order
%
% Output:
%   T         [#temp variables by 1]  double   vector of temporary terms
%

assert(length(T) >= 38);

T(1) = 1+params(73)/100;
T(2) = 100/(100+params(79))*T(1)^(-params(81));
T(3) = 1/T(2);
T(4) = params(72)/100;
T(5) = T(3)+T(4);
T(6) = T(5)+params(71)/100;
T(7) = 1-(1-params(59))/T(1);
T(8) = (T(6)-(1-params(59)))*(1-params(80))/params(80)/(params(80)^params(80)*(1-params(80))^(1-params(80))/(params(83)*(T(6)-(1-params(59)))^params(80)))^(1/(1-params(80)));
T(9) = params(83)*T(8)^(params(80)-1);
T(10) = T(1)*T(2);
T(11) = (1-params(87))*(1-params(87)*T(10))/params(87)/(1+params(62)*(params(83)-1));
T(12) = 1/(1+params(62)*(params(60)-1))*(1-params(86))*(1-T(10)*params(86))/(params(86)*(1+T(10)));
T(13) = params(66)/(T(5)-params(65));
T(14) = (T(9)*0.5+T(13)*params(69)*0.25)/params(70);
T(15) = params(64)/T(1);
T(16) = T(3)*(T(9)*0.5+T(13)*params(69)*0.25)*(1-1/params(70));
T(17) = T(14)-T(15)*(T(6)*T(9)*0.5+params(69)*0.25*T(5)*T(13)-T(16));
T(18) = (1-params(64))/(1-T(1)*(T(9)*0.5*(T(6)-T(3))+params(69)*0.25*T(4)*T(13)+T(3)*T(14))/T(14)*T(2)*params(64));
T(19) = T(2)*T(18);
T(20) = (T(9)*0.5*(T(6)-T(3))*T(19)+params(69)*0.25*T(13)*T(4)*T(19)+T(14)*T(3)*T(19))/(T(9)*0.5+params(69)*0.25*T(13)*T(4)/(T(6)-T(3)));
T(21) = (T(6)-T(3))*T(19)/(T(20)-(T(6)-T(3))*T(19));
T(22) = params(78)*(T(8)*T(9))^(-1);
T(23) = 1/(1+T(10));
T(24) = T(1)^2;
T(25) = (params(62)-1)/params(62)*(T(6)-(1-params(59)));
T(26) = params(85)/T(1);
T(27) = (1-T(26))/(params(81)*(1+T(26)));
T(28) = 1/(1-T(26));
T(29) = T(10)/(1+T(10));
T(30) = T(20)/(T(20)-(T(6)-T(3))*T(19));
T(31) = params(67)+T(2)*params(64)*params(106)*(T(21)*params(67)+T(3)*T(18))/(1-T(2)*params(64)*params(106)*(1+T(21)));
T(32) = (T(3)-1/(1+params(75)/100))/T(22);
T(33) = T(17)*y(58);
T(34) = T(17)/(T(9)*0.5/T(1)+T(13)*params(69)*0.25/T(1))/T(1);
T(35) = params(69)*T(5)*T(13)/T(1);
T(36) = T(9)*0.5*T(22)/(T(9)*T(22));
T(37) = params(95)/(1-params(95))*(1-(params(107)+params(108))-params(108)*(-params(107)));
T(38) = params(96)/(1-params(96))*(1-(params(109)+params(110))-params(110)*(-params(109)));

end
