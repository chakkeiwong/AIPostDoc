#!/usr/bin/env python3
"""Deterministic checks of the new local derivation steps; no model execution."""
import hashlib
import json
from pathlib import Path

import sympy as s


rows = []


def equal(name, actual, expected, scope):
    residual = s.simplify(actual - expected)
    rows.append({"name": name, "scope": scope, "actual": str(actual),
                 "expected": str(expected), "residual": str(residual),
                 "passed": residual == 0})


theta, eta, lam = s.symbols("theta eta lambda", positive=True)
nu = theta * lam / (1 + lam)
phi = eta / (theta - nu)
equal("optimized_bank_marginal_value", eta + nu * phi, (1 + lam) * eta,
      "Binding interior branch; aggregate prices and continuation values fixed.")

# Differentiate the original two-date installation technology before evaluating
# its local expansion. A quadratic Taylor jet represents arbitrary S with the
# stated S(gamma)=S'(gamma)=0 and S''(gamma)=curvature.
I, Ilag, Ilead, v, vlead = s.symbols("I Ilag Ilead v vlead", positive=True)
gamma, curvature, Ibar, beta, sig = s.symbols(
    "gamma curvature Ibar beta sigma_c", positive=True)
tau = s.symbols("tau", real=True)
iv, ilag, ilead, vv, vnext, q, qnext, m, mnext = s.symbols(
    "i ilag ilead vdev vnext q qnext m mnext", real=True)
g = I / Ilag
glead = Ilead / I
Scurrent = curvature * (g - gamma) ** 2 / 2
Sfuture = curvature * (glead - gamma) ** 2 / 2
Gcurrent = s.exp(v) * (1 - Scurrent) * I
Gfuture = s.exp(vlead) * (1 - Sfuture) * Ilead
dc = s.diff(Gcurrent, I)
df = s.diff(Gfuture, I)
sub = {I: Ibar * s.exp(tau * iv),
       Ilag: Ibar / gamma * s.exp(tau * ilag),
       Ilead: Ibar * gamma * s.exp(tau * ilead),
       v: tau * vv, vlead: tau * vnext}
dc_path = dc.subs(sub, simultaneous=True)
df_path = df.subs(sub, simultaneous=True)
linear = lambda expr: s.simplify(s.diff(expr, tau).subs(tau, 0))
equal("current_installation_constant", dc_path.subs(tau, 0), s.Integer(1),
      "Steady marginal installation with S and S-prime zero.")
equal("current_installation_first_order", linear(dc_path),
      vv - gamma**2 * curvature * (iv - ilag),
      "Independent differentiation of G-current with respect to current I.")
equal("future_installation_constant", df_path.subs(tau, 0), s.Integer(0),
      "Zero steady future derivative eliminates first-order multiplier products.")
equal("future_installation_first_order", linear(df_path),
      gamma**3 * curvature * (ilead - iv),
      "Independent differentiation through the denominator of next growth ratio.")
foc = (s.exp(tau * q) * dc_path
       + beta * gamma**(-sig) * s.exp(tau * (mnext - m + qnext)) * df_path - 1)
expected_foc = (q + vv - gamma**2 * curvature * (iv - ilag)
                + beta * gamma**(1 - sig) * gamma**2 * curvature * (ilead - iv))
equal("investment_growth_weight", linear(foc), expected_foc,
      "FOC divided by current marginal utility; equality is first order.")

# Directly differentiate the utilization payoff at its interior optimum.
rbar, a2, zdev, rdev, kdev, kbar = s.symbols(
    "rbar a2 zdev rdev kdev kbar", positive=True)
Z = s.exp(tau * zdev)
rent = rbar * s.exp(tau * rdev)
cost = rbar * (Z - 1) + a2 * (Z - 1) ** 2 / 2
net_rent = rent * Z - cost
equal("net_rental_envelope", linear(net_rent) / rbar, rdev,
      "a(1)=0 and a-prime(1)=rbar; utilization movement cancels.")
equal("resource_utilization_cost", linear(cost * kbar * s.exp(tau * kdev)),
      rbar * kbar * zdev,
      "No first-order inherited-capital term when a(1)=0.")

delta, qp, rhat, Mhat = s.symbols("delta qnext rhat Mhat", real=True)
Mbar = 1 / (rbar + 1 - delta)
priced = Mbar * s.exp(tau * Mhat) * (
    rbar * s.exp(tau * rhat) + (1 - delta) * s.exp(tau * qp))
q1 = Mbar * (1 - delta)
equal("capital_pricing_first_order", linear(priced),
      Mhat + q1 * qp + (1 - q1) * rhat,
      "Q-star=1; deterministic steady state, expectation then taken linearly.")
rd = s.symbols("rd", real=True)
equal("kernel_from_deposit_euler", (mnext - m).subs(m, mnext + rd), -rd,
      "Log bond Euler includes the deposit premium in rd.")
kprev = s.symbols("kprev", real=True)
chi = 1 - (1 - delta) / gamma
capital = ((1 - delta) / gamma * s.exp(tau * kprev)
           + chi * s.exp(tau * (iv + vv)))
equal("capital_accumulation_shares", linear(capital),
      (1 - delta) / gamma * kprev + chi * (iv + vv),
      "Positive steady investment assumes gamma>1-delta.")

yield_net = s.symbols("yield_net", positive=True)
ratio = 1 / (1 + yield_net)
equal("consol_geometric_sum", ratio / (1 - ratio), 1 / yield_net,
      "Unit coupons, positive net yield; convergent geometric series.")
prices = list(map(s.Rational, [10, 12, 9, 13, 11]))
returns = [(1 + b) / a for a, b in zip(prices[:-1], prices[1:])]
discount_product = s.Integer(1)
coupon_sum = s.Integer(0)
for realized in returns:
    discount_product *= realized
    coupon_sum += 1 / discount_product
equal("finite_pathwise_coupon_expansion", coupon_sum + prices[-1] / discount_product,
      prices[0], "Four coupons plus remaining price; returns constructed from dated payoffs.")
inverse_mean = 1 / ((s.Rational(1) + s.Rational(2)) / 2)
mean_inverse = (s.Rational(1) + s.Rational(1, 2)) / 2
rows.append({"name": "expectation_reciprocal_counterexample", "passed": mean_inverse != inverse_mean,
             "expectation_of_reciprocal": str(mean_inverse),
             "reciprocal_of_expectation": str(inverse_mean),
             "scope": "Exact equal-probability two-state arithmetic; no simulation."})
equal("yield_price_20", s.Rational(1, 20), s.Rational(5, 100), "Teaching example.")
equal("yield_price_25", s.Rational(1, 25), s.Rational(4, 100), "Teaching example.")

here = Path(__file__).resolve().parent
release = here.parents[1]
inputs = {f: hashlib.sha256((release / "source" / f).read_bytes()).hexdigest()
          for f in ("parts_ii_iii_causal_reader_route.tex", "sme_scene_macro.tex")}
result = {"status": "passed" if all(r["passed"] for r in rows) else "failed",
          "scope": "Selected deterministic local algebra, not whole-model correctness or readability.",
          "sympy_version": s.__version__, "source_hashes": inputs, "checks": rows}
(here / "ch4_5_local_algebra_checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "checks": len(rows)}, indent=2))
raise SystemExit(0 if result["status"] == "passed" else 1)
