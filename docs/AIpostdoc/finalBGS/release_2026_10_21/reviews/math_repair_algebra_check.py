"""Deterministic primitive/collection checks for the edited Ch6--11 equations.

This is a focused document diagnostic, not a DSGE simulation or a proof that
the manuscript, source model, stochastic approximation, or release is correct.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path
from time import perf_counter

import sympy as sp


START = perf_counter()
HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "source"
checks = {}


def check(name, residual, anchor):
    residual = sp.simplify(residual)
    checks[name] = {"anchor": anchor, "residual": str(residual), "passed": residual == 0}


h = sp.symbols("h", real=True)
# SW investment: differentiate exact installation technology at both dates.
I, Ip, In, g, phi, v, vn = sp.symbols("I Ip In gamma varphi v vn", positive=True)
S = lambda x: phi * (x - g) ** 2 / 2
G = sp.exp(v) * (1 - S(I / Ip)) * I
Gn = sp.exp(vn) * (1 - S(In / I)) * In
x, xn = I / Ip, In / I
check("investment_current_derivative", sp.diff(G, I) - sp.exp(v) * (1 - S(x) - x * phi * (x-g)), "eq:sw-foc-investment-complete")
check("investment_future_denominator_derivative", sp.diff(Gn, I) - sp.exp(vn) * xn**2 * phi * (xn-g), "eq:sw-foc-investment-complete")
i, ip, ine, q, ve, M, b = sp.symbols("i ip ine q ve M b")
xh = g * sp.exp(h * (i-ip))
xnh = g * sp.exp(h * (ine-i))
rhs = sp.exp(h*(q+ve)) * (1-S(xh)-xh*phi*(xh-g)) + M * phi*(xnh-g)*xnh**2
linear = sp.diff(rhs, h).subs(h, 0).subs(M, b/g)
target = q+ve-g**2*phi*(i-ip)+b*g**2*phi*(ine-i)
check("investment_linearization_raw_growth", linear-target, "eq:sw-investment-foc-linear")
Di = (1+b)*g**2*phi
i_solution = (g**2*phi*ip+b*g**2*phi*ine+q+ve)/Di
check("investment_collection", target.subs(i, i_solution), "eq:sw-investment-collect")

# Resource shares with zero steady utilization cost: no capital perturbation.
C, Iv, K, Gov, ac, c, ii, kk, zz, gg = sp.symbols("C Iv K Gov ac c ii kk zz gg")
resource = C*sp.exp(h*c)+Iv*sp.exp(h*ii)+ac*(sp.exp(h*zz)-1)*K/g*sp.exp(h*kk)+Gov*sp.exp(h*gg)
check("resource_first_differential", sp.diff(resource,h).subs(h,0)-(C*c+Iv*ii+ac*K/g*zz+Gov*gg), "eq:sw-resource")

# Consumption derivative and MRS from the stated nonseparable utility.
C0, Cold, habit, L, sigc, sigl = sp.symbols("C0 Cold habit L sigc sigl", positive=True)
utility = (C0-habit*Cold)**(1-sigc)/(1-sigc)*sp.exp((sigc-1)*L**(1+sigl)/(1+sigl))
uc = sp.diff(utility,C0)
check("household_MRS", -sp.diff(utility,L)/uc-L**sigl*(C0-habit*Cold), "eq:sw-marginal-utility-linear")
check("marginal_utility_consumption_derivative", sp.diff(sp.log(uc), C0)+sigc/(C0-habit*Cold), "eq:sw-marginal-utility-linear")
check("marginal_utility_hours_log_derivative", L*sp.diff(sp.log(uc), L)-(sigc-1)*L**(sigl+1), "eq:sw-marginal-utility-linear")

# Kimball bracket: levels and log-elasticity curvature have separate roles.
eta, ep, re, mc, ee = sp.symbols("eta ep re mc ee", positive=True)
etah = eta*sp.exp(h*(ep*re+ee))
mh = (eta-1)/eta*sp.exp(h*mc)
rh = sp.exp(h*re)
F = 1-etah+etah*mh/rh
D = 1+ep/(eta-1)
u = -ee/(eta-1)
check("Kimball_FOC_bracket", sp.diff(F,h).subs(h,0)+(eta-1)*(D*re-mc-u), "eq:sw-reset-price-recursion")
xi = sp.symbols("xi", positive=True)
Cp = (1-xi)/xi
check("unattenuated_aggregation_forecast", b*xi*(1+Cp)-b, "eq:sw-price-collect-before-divide")

# Price and wage collections, with future variables treated as conditional means.
p, pm, pn, iw, wp, w, wn, mrs, kp, shock = sp.symbols("p pm pn iw wp w wn mrs kp shock")
price_res = (p-iw*pm)-b*(pn-iw*p)-kp*(mc+shock)
price_col = (1+b*iw)*p-iw*pm-b*pn-kp*(mc+shock)
check("price_collection", price_res-price_col, "eq:sw-price-collect")
wage_res = w-wp+p-iw*pm-b*(wn-w+pn-iw*p)-kp*(mrs-w+shock)
wage_col = (1+b)*w-wp-b*wn-b*pn+(1+b*iw)*p-iw*pm-kp*(mrs-w+shock)
check("wage_collection", wage_res-wage_col, "eq:sw-wage-collect")

# Net installed-capital payoff under the source's utilization convention.
mc0, mpk, d, yg, kpstock, util, qt, qp = sp.symbols("mc0 mpk delta yg kpstock util qt qp")
payoff = mc0*sp.exp(h*mc)*(mpk*sp.exp(h*(yg-kpstock))-mpk*(sp.exp(h*util)-1))+(1-d)*sp.exp(h*qt)
R = payoff/sp.exp(h*qp)
Rbar = mc0*mpk+1-d
linear_R = sp.diff(R,h).subs(h,0)
check("installed_payoff_utilization_cancellation", linear_R-(mc0*mpk*(mc+yg-kpstock-util)+(1-d)*qt-Rbar*qp), "eq:sw-to-bgs-c62")
Y, fixed, y = sp.symbols("Y fixed y", positive=True)
check("gross_net_output_conversion", sp.diff(sp.log(Y*sp.exp(h*y)+fixed),h).subs(h,0)-y/((Y+fixed)/Y), "eq:sw-to-bgs-c62")

# GK Calvo derivative and finite-horizon realized-return identity.
pprice, P, marginal, eps, Yd = sp.symbols("pprice P marginal eps Yd", positive=True)
demand = (pprice/P)**(-eps)*Yd
profit = (pprice/P-marginal)*demand
check("GK_Calvo_profit_derivative", sp.diff(profit,pprice)-(1-eps)/pprice*(pprice/P-eps/(eps-1)*marginal)*demand, "eq:s08-gk-eq35-eq37-retail-calvo")
ps = sp.symbols("p0:5", positive=True)
returns = [(1+ps[j+1])/ps[j] for j in range(4)]
finite = sum(1/sp.prod(returns[:j]) for j in range(1,5))+ps[4]/sp.prod(returns)
check("consol_finite_path_identity", finite-ps[0], "eq:s08-gk-eq26-consol-price")

# Repaired scalar example checks the equations as well as sign/tail claims.
a, rho, rate, policy = map(sp.Rational, ["0.5","0.2","1.05","1"])
slope, intercept, future = map(sp.Rational, ["0.1","0.05","0.075"])
check("ordinary_slope_root", a*slope**2-(1+rate*policy)*slope+rho, "eq:reader-p23-terminal-coefficients")
check("ordinary_intercept", intercept*(1+rate*policy-a*(1+slope))-future, "eq:reader-p23-terminal-coefficients")
one = -sp.Rational(39,38)
one_next = -sp.Rational(1,19)
check("one_binding_equation", one-a*one_next+1, "eq:sme-obc-one-period-number")
check("one_continuation", one_next-slope*one-intercept, "eq:sme-obc-one-period-number")
two, two_next, exit_q = -sp.Rational(18,17),-sp.Rational(2,17),sp.Rational(13,340)
check("two_today_binding_equation", two-a*two_next+1, "eq:sme-obc-two-period-numbers")
check("two_tomorrow_binding_equation", two_next-a*exit_q-rho*two-future, "eq:sme-obc-two-period-numbers")
check("two_exit_continuation", exit_q-slope*two_next-intercept, "eq:sme-obc-two-period-numbers")
tail_q = slope*exit_q+intercept
check("two_exit_slack_equation", (1+rate*policy)*exit_q-a*tail_q-rho*two_next-future, "eq:sme-obc-two-period-numbers")

# Terminal-conditioned initial values are not forward iterates from zero.
for duration, val in [(1,"-1.25"),(2,"-2.8125"),(3,"-4.765625")]:
    n=sp.Rational("0.8")
    check(f"terminal_control_k{duration}", n**duration*sp.Rational(val)+sum(n**j for j in range(duration)), "sme_scene_efficient_obc.tex: one stored map")

# State/control recursion obtained by substitution into the binding blocks.
P11,P12,P21,P22,M11,M21,hs,hc,fs,fi,s,bound=sp.symbols("P11 P12 P21 P22 M11 M21 hs hc fs fi s bound")
gs=(M11*s+hs*bound-P12*fi*bound)/(P11+P12*fs)
cs=(P21+P22*fs)*gs-M21*s+P22*fi*bound-hc*bound
cn=fs*gs+fi*bound
check("binding_state_recursion", P11*gs+P12*cn-M11*s-hs*bound, "eq:boehl-g-recursion")
check("binding_control_recursion", P21*gs+P22*cn-M21*s-cs-hc*bound, "eq:boehl-f-recursion")

source_hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [SOURCE/"bgs_mathematical_economic_teaching_reconstruction.tex",SOURCE/"parts_ii_iii_causal_reader_route.tex",SOURCE/"sme_scene_obc.tex",SOURCE/"sme_scene_efficient_obc.tex"]}
result={
    "scope":"deterministic primitive derivatives, exact finite identities, coefficient collections and scalar equation checks; no model run",
    "baseline":"protected August source, whose defects were diagnosed separately",
    "pass_criterion":"every listed exact residual equals zero; scalar tail proof also needs slope>=0 and intercept>0",
    "veto":"a nonzero residual blocks its associated repaired chain until corrected",
    "limitations":"SymPy does not verify source attribution, manuscript transcription, stochastic scope, economic model completeness or reader comprehension; independent manuscript review and rendered inspection remain required",
    "command":"python3 docs/AIpostdoc/finalBGS/release_2026_10_21/reviews/math_repair_algebra_check.py",
    "python":platform.python_version(),"sympy":sp.__version__,"cpu_only":True,"random_seed":"N/A: exact deterministic algebra",
    "source_hashes_at_check":source_hashes,"checks":checks,
    "scalar_signs":{"one_next_negative":bool(one_next<0),"two_binding_negative":bool(two<0 and two_next<0),"exit_positive":bool(exit_q>0),"positive_tail_preserved":bool(slope>=0 and intercept>0)},
    "all_passed":all(v["passed"] for v in checks.values()),"wall_seconds":perf_counter()-START,
}
(HERE/"math_repair_algebra_checks.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"checks":len(checks),"all_passed":result["all_passed"],"scalar_signs":result["scalar_signs"],"wall_seconds":result["wall_seconds"]}))
assert result["all_passed"]
