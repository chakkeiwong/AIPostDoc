function T = dynamic_resid_tt(T, y, x, params, steady_state, it_)
% function T = dynamic_resid_tt(T, y, x, params, steady_state, it_)
%
% File created by Dynare Preprocessor from .mod file
%
% Inputs:
%   T             [#temp variables by 1]     double  vector of temporary terms to be filled by function
%   y             [#dynamic variables by 1]  double  vector of endogenous variables in the order stored
%                                                    in M_.lead_lag_incidence; see the Manual
%   x             [nperiods by M_.exo_nbr]   double  matrix of exogenous variables (in declaration order)
%                                                    for all simulation periods
%   steady_state  [M_.endo_nbr by 1]         double  vector of steady state values
%   params        [M_.param_nbr by 1]        double  vector of parameter values in declaration order
%   it_           scalar                     double  time period for exogenous variables for which
%                                                    to evaluate the model
%
% Output:
%   T           [#temp variables by 1]       double  vector of temporary terms
%

assert(length(T) >= 39);

T(1) = 1+params(73)/100;
T(2) = params(72)/100;
T(3) = T(1)^2;
T(4) = params(85)/T(1);
T(5) = (1-T(4))/(params(81)*(1+T(4)));
T(6) = 1/(1-T(4));
T(7) = params(64)/T(1);
T(8) = params(95)/(1-params(95))*(1-(params(107)+params(108))-params(108)*(-params(107)));
T(9) = params(96)/(1-params(96))*(1-(params(109)+params(110))-params(110)*(-params(109)));
T(10) = 100/(100+params(79))*T(1)^(-params(81));
T(11) = 1/T(10);
T(12) = T(2)+T(11);
T(13) = params(71)/100+T(12);
T(14) = 1-(1-params(59))/T(1);
T(15) = (1-params(80))/params(80)*(T(13)-(1-params(59)))/(params(80)^params(80)*(1-params(80))^(1-params(80))/(params(83)*(T(13)-(1-params(59)))^params(80)))^(1/(1-params(80)));
T(16) = params(83)*T(15)^(params(80)-1);
T(17) = T(1)*T(10);
T(18) = (1-params(87))*(1-params(87)*T(17))/params(87)/(1+params(62)*(params(83)-1));
T(19) = 1/(1+params(62)*(params(60)-1))*(1-params(86))*(1-params(86)*T(17))/(params(86)*(1+T(17)));
T(20) = params(66)/(T(12)-params(65));
T(21) = (0.5*T(16)+params(69)*0.25*T(20))/params(70);
T(22) = T(11)*(1-1/params(70))*(0.5*T(16)+params(69)*0.25*T(20));
T(23) = T(21)-T(7)*(T(13)*0.5*T(16)+params(69)*0.25*T(12)*T(20)-T(22));
T(24) = (1-params(64))/(1-T(1)*(0.5*T(16)*(T(13)-T(11))+params(69)*0.25*T(2)*T(20)+T(11)*T(21))/T(21)*params(64)*T(10));
T(25) = T(10)*T(24);
T(26) = (0.5*T(16)*(T(13)-T(11))*T(25)+params(69)*0.25*T(20)*T(2)*T(25)+T(21)*T(11)*T(25))/(0.5*T(16)+params(69)*0.25*T(20)*T(2)/(T(13)-T(11)));
T(27) = (T(13)-T(11))*T(25)/(T(26)-(T(13)-T(11))*T(25));
T(28) = params(78)*(T(15)*T(16))^(-1);
T(29) = 1/(1+T(17));
T(30) = (params(62)-1)/params(62)*(T(13)-(1-params(59)));
T(31) = (params(81)-1)*T(16)*(1-params(80))*1/params(60)/params(80)*(T(13)-(1-params(59)))/(1-params(61)-T(1)*T(14)*T(16))/(params(81)*(1+T(4)));
T(32) = 1/(1+params(89)*T(17));
T(33) = T(26)/(T(26)-(T(13)-T(11))*T(25));
T(34) = params(67)+params(106)*params(64)*T(10)*(params(67)*T(27)+T(11)*T(24))/(1-params(106)*params(64)*T(10)*(1+T(27)));
T(35) = (T(11)-1/(1+params(75)/100))/T(28);
T(36) = y(96)*T(23);
T(37) = T(23)/(0.5*T(16)/T(1)+params(69)*0.25*T(20)/T(1))/T(1);
T(38) = params(69)*T(12)*T(20)/T(1);
T(39) = 0.5*T(16)*T(28)/(T(16)*T(28));

end
