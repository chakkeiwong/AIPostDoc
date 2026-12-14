"""Deterministic checks of selected document derivations, not model experiments.

Run from any directory with the existing system Python/SymPy installation.
The JSON records the identities actually checked; it does not certify prose,
source fidelity, a complete DSGE model, or the historical numerical results.
"""

import hashlib
import json
from pathlib import Path

import sympy as s


checks = []


def identity(name, lhs, rhs, assumptions):
    residual = s.simplify(lhs - rhs)
    assert residual == 0, (name, residual)
    checks.append({"name": name, "residual": str(residual), "assumptions": assumptions})


p, mc, pbar, y, elasticity = s.symbols("p mc pbar y elasticity", positive=True)
demand = (p / pbar) ** (-elasticity) * y
identity(
    "Calvo profit product derivative",
    s.diff((p - mc) * demand, p),
    demand / p * ((1 - elasticity) * p + elasticity * mc),
    "Price positive; common nominal marginal cost and aggregate demand held fixed.",
)
beta, xi, iota, pi, pi_lag, epi, marginal_cost = s.symbols(
    "beta xi iota pi pi_lag epi marginal_cost"
)
kappa = (1 - xi) * (1 - beta * xi) / xi
reset_residual = (
    xi / (1 - xi) * pi
    - (1 - beta * xi) * marginal_cost
    - beta * xi * (xi / (1 - xi) * epi + epi)
)
identity(
    "Calvo recursion plus price index implies Phillips curve",
    reset_residual * (1 - xi) / xi,
    pi - beta * epi - kappa * marginal_cost,
    "First-order, no indexation, zero trend inflation, 0<xi<1.",
)
identity(
    "Indexed inflation collects the current coefficient",
    pi - iota * pi_lag - beta * (epi - iota * pi),
    (1 + beta * iota) * pi - iota * pi_lag - beta * epi,
    "First-order indexed reset and aggregation recursions already established.",
)

ak, ab, n, liquidity, rk, rb, rd, rl = s.symbols("Ak Ab N L Rk Rb Rd RL")
identity(
    "Bank deposits include liquidity before collecting funding spreads",
    rk * ak + rb * ab - rd * (ak + ab - n - liquidity) - rl * liquidity,
    (rk - rd) * ak + (rb - rd) * ab + rd * n + (rd - rl) * liquidity,
    "All positions in common real value units; all returns indexed by receipt date.",
)
theta, ratio, rho, mu, divert, omega = s.symbols("theta M rho mu lambdaL Omega")
nu = (beta * omega * (rd - rl) + beta * theta * ratio * rho * mu * divert) / (
    1 - beta * theta * ratio * rho * (1 + mu)
)
identity(
    "Literal C.38 steady fixed point",
    nu,
    beta * omega * (rd - rl) + beta * theta * ratio * rho * ((1 + mu) * nu + mu * divert),
    "Nonzero denominator; finite forward valuation additionally needs absolute multiplier<1.",
)
by, r = s.symbols("bY R")
nu_y = by * theta * rho * (mu * divert + omega * r) / (1 - by * theta * rho * (1 + mu))
identity(
    "Historical YAML fixed point is separately solved",
    nu_y,
    by * theta * rho * ((1 + mu) * nu_y + mu * divert + omega * r),
    "bY=beta*gamma**(-sigma_c); nonzero denominator; no claimed C.38 equivalence.",
)

growth, curvature, discount, q, v, inv, inv_lag, einv = s.symbols(
    "gamma curvature b q v i i_lag Ei_next"
)
coefficient = growth**2 * curvature
solution = (inv_lag + discount * einv + (q + v) / coefficient) / (1 + discount)
identity(
    "Investment primitive-to-divided-shock collection",
    (coefficient * (inv - inv_lag) - discount * coefficient * (einv - inv)).subs(inv, solution),
    q + v,
    "Expansion of raw I/I_lag at gamma; nonzero curvature and 1+b; v is primitive log efficiency.",
)

capital, labor, productivity, alpha, fixed = s.symbols("K L A alpha Phi", positive=True)
net_output = productivity * capital**alpha * labor ** (1 - alpha) - fixed
identity(
    "Fixed-cost marginal product uses gross output",
    s.diff(net_output, capital),
    alpha * (net_output + fixed) / capital,
    "Positive inputs, Cobb-Douglas variable production, constant fixed cost.",
)

bank_examples = []
for purchase in (0, 20, 40, 60):
    spread = max(s.Rational(0), s.Rational(120 - purchase - 4 * 20, 10))
    household = 10 * spread
    bank = 120 - purchase - household
    assert bank <= 80 and bank >= 0 and spread * (80 - bank) == 0
    assert bank + household + purchase == 120
    bank_examples.append({"purchase": purchase, "spread": str(spread), "household": str(household), "bank": str(bank)})
checks.append({"name": "Hard-cap allocations and complementary slackness", "allocations": bank_examples})

# An independently evaluated shared scalar continuation, including exit/tail.
a, lag, sensitivity, policy, slope, intercept = map(s.Rational, (".5", ".2", "1.05", "1", ".1", ".05"))
future_force = s.Rational(".075")
identity("Scalar slack continuation slope", a * slope**2 - (1 + sensitivity * policy) * slope + lag, 0, "Same scalar model and policy coefficient.")
identity("Scalar slack continuation intercept", intercept * (1 + sensitivity * policy - a * (1 + slope)), future_force, "Future deterministic forcing equals .075.")
one = (-1 + a * intercept) / (1 - a * slope)
one_exit = slope * one + intercept
two_q, next_q = s.symbols("two_q next_q")
two = s.solve([two_q - a * next_q + 1, next_q - a * (slope * next_q + intercept) - lag * two_q - future_force], [two_q, next_q])
exit_q = slope * two[next_q] + intercept
assert one_exit < 0 and two[two_q] < 0 and two[next_q] < 0 and exit_q > 0
assert 0 < slope < 1 and intercept > 0
checks.append({"name": "One-period failure and two-period valid scalar spell", "one": str(one), "one_exit": str(one_exit), "two": str(two[two_q]), "next": str(two[next_q]), "exit": str(exit_q), "tail": "Positive affine map with slope .1 preserves positivity and converges to 1/18."})

path = Path(__file__)
result = {"status": "selected_algebra_checks_passed", "sympy": s.__version__, "script_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "checks": checks, "limit": "These checks establish the listed conditional algebra, not whole-document acceptance or new scientific results."}
target = path.with_name("selected_algebra_results.json")
target.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"checks": len(checks), "status": result["status"], "output": str(target)}))
