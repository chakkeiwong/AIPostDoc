"""Bounded source preservation and exact teaching checks; no release verdict."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import difflib
import hashlib
import json
import re

OUT = Path(__file__).resolve().parent
R = OUT.parents[1]
BASE = R / "build_evidence/recurrence_exec_v57/source"
CUR = R / "source"
names = ["part_iv_candidate_and_evidence_archive.tex",
         "parts_v_vi_scientific_reader_route.tex", "forensic_introduction.tex"]
checks = {}
norm = lambda x: re.sub(r"\s+", "", x)
details = {}
for n in names:
    old, new = (BASE/n).read_text(), (CUR/n).read_text()
    for env in ["equation", "equation*", "align", "align*"]:
        pat = re.escape(chr(92)+"begin{"+env+"}") + r"(.*?)" + re.escape(chr(92)+"end{"+env+"}")
        a,b = (Counter(map(norm,re.findall(pat,s,re.S))) for s in [old,new])
        checks[f"{n}:{env}_preserved"] = not(a-b)
    for cmd in ["label", "ref", "eqref", "cite"]:
        pat = re.escape(chr(92)+cmd+"{") + r"([^}]+)" + re.escape("}")
        a,b = (Counter(re.findall(pat,s)) for s in [old,new])
        checks[f"{n}:{cmd}_preserved"] = not(a-b)
    if n.startswith("part_iv"):
        old = old.replace("(l,k)=(6,64).",
                          r"(l_{\max}^{\mathrm{arg}},k_{\max}^{\mathrm{arg}})=(6,64).")
    # Use explicit delimiters to avoid conflating numbered and unnumbered math.
    def displays(s):
        return Counter(map(norm,re.findall(re.escape("\\[")+r"(.*?)"+re.escape("\\]"),s,re.S)))
    checks[f"{n}:unnumbered_preserved_except_declared_horizon_notation"] = not(displays(old)-displays(new))
    decimals = lambda s: Counter(re.findall(r"(?<![\w.])-?\d+\.\d+(?![\w.])",s))
    checks[f"{n}:historical_decimals_preserved"] = not(decimals(old)-decimals(new))
    details[n] = {"baseline_sha256":hashlib.sha256((BASE/n).read_bytes()).hexdigest(),
                  "candidate_sha256":hashlib.sha256((CUR/n).read_bytes()).hexdigest()}
    (OUT/f"v57_v58_{n}.diff").write_text("".join(difflib.unified_diff(
        (BASE/n).read_text().splitlines(True),(CUR/n).read_text().splitlines(True),
        fromfile=f"v57/{n}",tofile=f"v58/{n}")))
changed = sorted(p.name for p in CUR.glob("*.tex") if p.read_bytes()!=(BASE/p.name).read_bytes())
checks["only_three_intended_sources_changed"] = changed==sorted(names)
n=names[0]; flag=r"\ifdefined\bgsrenderdetailedcandidateevidence"
checks["earlier_chapter16_branch_unchanged"] = (BASE/n).read_text().split(flag)[0]==(CUR/n).read_text().split(flag)[0]
n=names[1]
strip_layout=lambda s:re.sub(r"(?m)^\\Needspace\{[^\n]+\}\n","",s)
checks["chapter20_change_is_layout_only"] = strip_layout((BASE/n).read_text())==strip_layout((CUR/n).read_text())
checks["covariance_floor_example_exact"] = [max(F(4),F(4,100)),max(F(-1,100),F(4,100))]==[F(2)**2,F(1,5)**2]
checks["toy_spell_exit_fails_after_valid_prefix"] = F(2,100)>=0 and F(-1,100)<=0 and F(-3,100)<=0 and F(-4,100)<0
record={"baseline":"recurrence_exec_v57","checks":checks,"all_pass":all(checks.values()),
        "changed_sources":changed,"sources":details,
        "declared_display_change":"Search settings relabeled as horizon arguments; historical 6 and 64 retained. Selector dates are an added display.",
        "scope":"Preservation and illustrative exact arithmetic only. No scientific run, full source audit, reader acceptance or release verdict."}
(OUT/"ch23_v58_focused_checks.json").write_text(json.dumps(record,indent=2)+"\n")
print(json.dumps({"all_pass":record["all_pass"],"checks":len(checks),"failed":[k for k,v in checks.items() if not v]},indent=2))
raise SystemExit(0 if record["all_pass"] else 1)
