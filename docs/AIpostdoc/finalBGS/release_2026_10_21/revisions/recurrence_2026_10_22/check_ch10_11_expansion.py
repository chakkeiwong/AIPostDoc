"""Focused deterministic checks for the v24-to-v25 teaching expansion.

Checks algebra and source preservation only; no model run or reader verdict.
"""
import argparse
import difflib
import hashlib
import json
import re
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--version", default="v25")
version = parser.parse_args().version
if not re.fullmatch(r"v[0-9]+", version):
    parser.error("version must be v followed by digits")
RELEASE = HERE.parents[1]
NAME = "bgs_mathematical_economic_teaching_reconstruction.tex"
before_path = RELEASE / "build_evidence/recurrence_exec_v24/source" / NAME
after_path = RELEASE / "source" / NAME
before, after = before_path.read_text(), after_path.read_text()


def mat(name, rows, cols):
    return sp.Matrix(rows, cols, lambda i, j: sp.Symbol(f"{name}_{i}_{j}"))


def zero(matrix):
    return all(sp.simplify(value) == 0 for value in matrix)


checks = {}
# Exact symbolic first-period substitution, with an arbitrary invertible J.
# Setting B=J-A*P2 enforces J=A*P2+B without assuming commutation.
A, P2, J, C = [mat(name, 2, 2) for name in ("A", "P2", "J", "C")]
E = mat("E", 2, 1)
R2, D, X0 = [mat(name, 2, 1) for name in ("R2", "D", "X0")]
eps = sp.Symbol("eps")
B = J - A * P2
P1, R1, Q1 = -J.inv() * C, -J.inv() * (A * R2 + D), -J.inv() * E
X1 = P1 * X0 + R1 + Q1 * eps
checks["Q1_full_equilibrium_substitution"] = zero(
    A * (P2 * X1 + R2) + B * X1 + C * X0 + D + E * eps
)
# Augmentation: two economic variables and one innovation, with dated vectors.
Aa = A.row_join(sp.zeros(2, 1)).col_join(sp.zeros(1, 3))
Ba = B.row_join(sp.zeros(2, 1)).col_join(sp.Matrix([[0, 0, 1]]))
Ca = C.row_join(E).col_join(sp.zeros(1, 3))
zm, z, zp = [mat(name, 2, 1) for name in ("zm", "z", "zp")]
ep, epp = sp.symbols("epsilon_next epsilon_after_next")
ym, y, yp = zm.col_join(sp.Matrix([eps])), z.col_join(sp.Matrix([ep])), zp.col_join(sp.Matrix([epp]))
checks["augmentation_dated_rows"] = zero(
    Aa * yp + Ba * y + Ca * ym
    - (A * zp + B * z + C * zm + E * eps).col_join(sp.Matrix([ep]))
)
h, a, v = mat("h", 3, 1), mat("a", 1, 3), mat("v", 3, 1)
checks["outer_product_equals_source_kronecker"] = h * a == sp.kronecker_product(h, a)
checks["outer_product_loading"] = zero(h * (a * v) - (h * a) * v)

# General affine coefficient collection with 2 states and 2 controls.
# K is arbitrary invertible; P11=K-P12*F preserves the stated definition.
K, P12, P21, P22, M11, M21, F = [
    mat(name, 2, 2) for name in ("K", "P12", "P21", "P22", "M11", "M21", "F")
]
b, hs, hc, state = [mat(name, 2, 1) for name in ("b", "hs", "hc", "state")]
bound = sp.Symbol("bound")
P11 = K - P12 * F
gs, gb = K.inv() * M11, K.inv() * (hs - P12 * b)
fs, fb = (P21 + P22 * F) * gs - M21, (P21 + P22 * F) * gb + P22 * b - hc
next_state, control = gs * state + gb * bound, fs * state + fb * bound
next_control = F * next_state + b * bound
checks["affine_upper_row_all_coefficients"] = zero(
    P11 * next_state + P12 * next_control - M11 * state - hs * bound
)
checks["affine_lower_row_all_coefficients"] = zero(
    P21 * next_state + P22 * next_control - M21 * state - control - hc * bound
)

# Retained numerical example: exact arithmetic before rounded prose values.
q = sp.Rational
g_s = q(3, 5) / (1 + q(1, 4) * q(1, 2))
g_i = q(1, 10) * q(-1, 50) / (1 + q(1, 4) * q(1, 2))
f_s, f_i = q(2, 5) * g_s - q(1, 5), q(2, 5) * g_i
s0 = q(-1, 10)
s1, c0 = g_s * s0 + g_i, f_s * s0 + f_i
c1 = q(1, 2) * s1
chi0 = q(3, 10) * s0 + q(1, 10) * c0 + q(1, 50)
chi1 = q(3, 10) * s1 + q(1, 10) * c1 + q(1, 50)
checks["retained_numeric_coefficients"] = (g_s, g_i, f_s, f_i) == (q(8, 15), q(-2, 1125), q(1, 75), q(-4, 5625))
checks["retained_current_and_first_exit_signs_only"] = bool(chi0 < 0 <= chi1)
checks["gross_rate_sign_conventions_agree"] = all(
    (value - 1 >= 0) == (1 - value <= 0) for value in (q(99, 100), q(1), q(101, 100))
)
# Finite-sum check includes N with eigenvalue 1, where I-N is singular.
N = sp.Matrix([[1, 1], [0, q(1, 2)]])
sum_n = sum((N**i for i in range(4)), sp.zeros(2))
checks["finite_sum_telescopes_without_inverse"] = (sp.eye(2) - N) * sum_n == sp.eye(2) - N**4

patterns = {
    "labels": r"\\label\{[^}]+\}",
    "citations": r"\\cite\w*(?:\[[^\]]*\])?\{[^}]+\}",
    "numbered_displays": r"\\begin\{(equation|align|gather|multline)\}.*?\\end\{\1\}",
}
preservation = {}
for kind, pattern in patterns.items():
    old = [m.group(0) for m in re.finditer(pattern, before, re.S)]
    new = [m.group(0) for m in re.finditer(pattern, after, re.S)]
    preservation[kind] = {"before": len(old), "after": len(new), "identical_in_order": old == new}
record = {
    "baseline": str(before_path), "candidate": str(after_path),
    "source_sha256": hashlib.sha256(after_path.read_bytes()).hexdigest(),
    "checks": checks, "preservation": preservation,
    "scope": "Symbolic substitutions and retained illustrative arithmetic; no DSGE simulation, full-tail check, source-paper certification or reader acceptance.",
}
(HERE / f"ch10_11_{version}_focused_checks.json").write_text(json.dumps(record, indent=2) + "\n")
(HERE / f"v24_{version}_source.diff").write_text("".join(difflib.unified_diff(
    before.splitlines(True), after.splitlines(True), fromfile=str(before_path), tofile=str(after_path)
)))
print(json.dumps(record, indent=2))
assert all(checks.values())
assert all(row["identical_in_order"] for row in preservation.values())
