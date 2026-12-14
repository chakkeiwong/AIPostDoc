"""Bounded preservation/teaching checks; no release or model-validity verdict."""
from pathlib import Path
import collections
import difflib
import hashlib
import json
import re
from fractions import Fraction as F

OUT = Path(__file__).resolve().parent
R = OUT.parents[1]
BASE = R / "build_evidence/recurrence_exec_v54/source"
CUR = R / "source"
names = ["parts_v_vi_scientific_reader_route.tex", "errors_and_gaps_linear_synthesis.tex"]
checks = {}
details = {}
norm = lambda s: re.sub(r"\s+", "", s)
for name in names:
    old, new = (BASE / name).read_text(), (CUR / name).read_text()
    for env in ["equation", "equation*", "align", "align*"]:
        pattern = r"\\begin\{" + re.escape(env) + r"\}(.*?)\\end\{" + re.escape(env) + r"\}"
        a = collections.Counter(map(norm, re.findall(pattern, old, re.S)))
        b = collections.Counter(map(norm, re.findall(pattern, new, re.S)))
        checks[f"{name}:{env}_preserved"] = not (a-b)
    for cmd in ["label", "ref", "eqref", "cite"]:
        pattern = r"\\" + cmd + r"\{([^}]+)\}"
        a, b = (collections.Counter(re.findall(pattern, s)) for s in [old, new])
        checks[f"{name}:{cmd}_preserved"] = not (a-b)
    # One deliberate display clarification: explicitly evaluate M at steady state.
    old = old.replace(r"\bar M=\Lambda_{t+1}/\Lambda_t.",
                      r"\bar M=\left.\frac{\Lambda_{t+1}}{\Lambda_t}\right|_{\mathrm{steady}}.")
    a, b = (collections.Counter(map(norm,re.findall(r"\\\[(.*?)\\\]", s,re.S))) for s in [old,new])
    checks[f"{name}:old_unnumbered_preserved_with_declared_clarification"] = not(a-b)
    decimals = lambda s: collections.Counter(re.findall(r"(?<![\w.])-?\d+\.\d+(?![\w.])",s))
    checks[f"{name}:old_decimal_values_preserved"] = not(decimals(old)-decimals(new))
    details[name] = {"baseline_sha256":hashlib.sha256((BASE/name).read_bytes()).hexdigest(),
                     "candidate_sha256":hashlib.sha256((CUR/name).read_bytes()).hexdigest()}
changed = sorted(p.name for p in CUR.glob("*.tex") if p.read_bytes() != (BASE/p.name).read_bytes())
checks["only_two_intended_sources_changed"] = changed == sorted(names)
text = (CUR/names[0]).read_text()
synthesis = (CUR/names[1]).read_text()
checks["entrant_teaching_arithmetic"] = [F(1,10)*v for v in [100,80,170]] == [10,8,17]
checks["shock_teaching_arithmetic"] = F(25,1000)*F(199,100)*F(1,10) == F(4975,1000000)
checks["ridge_direction_matches_inspected_protocol_rounding"] = "(0.404,-0.532,-0.744)" in text and "dimensionless" in text
checks["sampler_axes_local"] = all(s in text for s in ["retained steps", "199 walkers", "54 parameter coordinates"])
checks["entrant_equilibrium_scope"] = "fixed-price example alone does not determine them" in synthesis
checks["bond_correction_remains_direct"] = "not as an equally valid return law" in synthesis
checks["posterior_vs_recovery_distinguished"] = "prerequisite for parameter recovery" in synthesis
checks["conclusion_no_author_acceptance_command"] = "The committee decision is now earned" not in text
checks["cross_sample_ranking_not_inferred"] = "likelihoods condition on different" in text and "not a common-data" in synthesis
checks["headline_values_preserved"] = all(s in text and s in synthesis for s in ["-0.8965292","+7.9447026","-1.1551950"])
diff = "".join("".join(difflib.unified_diff((BASE/n).read_text().splitlines(True),(CUR/n).read_text().splitlines(True),fromfile=f"v54/{n}",tofile=f"v55/{n}")) for n in names)
(OUT/"v54_v55_source.diff").write_text(diff)
result = {"baseline":"recurrence_exec_v54", "checks":checks, "all_pass":all(checks.values()),
          "changed_sources":changed,"sources":details,
          "declared_display_clarification":"Unnumbered liquidity marginal-utility ratio explicitly evaluated at steady state; numbered equations unchanged.",
          "scope":"Exact source preservation and local teaching arithmetic only; not fresh whole-book/source verification, stochastic evidence, or reader acceptance."}
(OUT/"ch21_22_v55_focused_checks.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"all_pass":result["all_pass"],"checks":len(checks),"failed":[k for k,v in checks.items() if not v],"changed_sources":changed},indent=2))
raise SystemExit(0 if result["all_pass"] else 1)
