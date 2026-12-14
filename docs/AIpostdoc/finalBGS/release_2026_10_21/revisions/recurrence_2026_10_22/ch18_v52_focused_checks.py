"""Local teaching algebra and source preservation, not model validation."""
from pathlib import Path
import difflib
import hashlib
import json
import re
from fractions import Fraction as F
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
BEFORE = ROOT / 'build_evidence/recurrence_exec_v51/source'
FROZEN = ROOT / 'build_evidence/recurrence_exec_v52/source'
AFTER = FROZEN if FROZEN.exists() else ROOT / 'source'
NAME = 'paper_appendix_mathematical_issues_reader_chapter.tex'
old, new = (BEFORE / NAME).read_text(), (AFTER / NAME).read_text()
checks = {}
bs = chr(92)
for env in ('equation', 'equation*', 'align', 'align*', 'tabular', 'tikzpicture'):
    pattern = re.escape(bs+'begin{'+env+'}') + '.*?' + re.escape(bs+'end{'+env+'}')
    checks[env + '_preserved'] = re.findall(pattern, old, re.S) == re.findall(pattern, new, re.S)
for token in ('label','ref','eqref','cite'):
    pattern = re.escape(bs+token+'{') + '[^}]*}'
    checks[token+'_preserved'] = re.findall(pattern,old) == re.findall(pattern,new)
pattern = re.escape(bs+'[') + '.*?' + re.escape(bs+']')
old_displays = re.findall(pattern, old, re.S)
new_displays = re.findall(pattern, new, re.S)
checks['all_old_unnumbered_displays_retained'] = all(x in new_displays for x in old_displays)
checks['bond_payoff'] = F(1) + F(9,10) * F(101,10) == F(1009,100)
checks['bond_return'] = F(1009,100) / 10 == F(1009,1000)
checks['source_entry_before_after'] = (F(1,10)*100, F(1,10)*80) == (10,8)
checks['total_and_hybrid_levels'] = (F(1,10)*170, F(1,10)*100) == (17,10)
checks['liquidity_share_units'] = 200 * F(2,100) == 4
A,B,Y,dY,L = s.symbols('A B Y dY L')
checks['liquidity_product'] = s.expand((Y+dY)*L-Y*L-dY*L) == 0
checks['fixed_point'] = s.simplify(A/(1-B)-A-B*A/(1-B)) == 0
checks['convergent_example'] = F(2,100)/(1-F(1,2)) == F(4,100)
checks['divergent_example_finite_quotient'] = F(2,100)/(1-F(11,10)) == F(-1,5)
checks['divergent_example_terms_grow'] = F(2,100)*F(11,10)**20 > F(2,100)*F(11,10)**10
route = 'part_iv_candidate_and_evidence_route.tex'
rb,ra=(BEFORE/route).read_text(),(AFTER/route).read_text()
checks['chapter17_layout_only'] = ra.replace(bs+'Needspace{24'+bs+'baselineskip}\n'+bs+'section{Experiment Three:',bs+'section{Experiment Three:') == rb
changed=[p.name for p in BEFORE.glob('*.tex') if p.read_bytes()!=(AFTER/p.name).read_bytes()]
checks['only_intended_sources'] = sorted(changed) == sorted([NAME,route])
result={'baseline':str(BEFORE),'candidate':str(AFTER),'source_sha256':hashlib.sha256((AFTER/NAME).read_bytes()).hexdigest(),'checks':checks,'all_pass':all(checks.values()),'numbered_equations':new.count(bs+'begin{equation}'),'retained_unnumbered_displays':len(old_displays),'new_unnumbered_displays':len(new_displays)-len(old_displays),'net_whitespace_words':len(new.split())-len(old.split()),'limits':'Local identities/examples and preservation; no historical model execution, original-source reread, full-model validity or human acceptance.'}
(OUT/'ch18_v52_focused_checks.json').write_text(json.dumps(result,indent=2)+'\n')
(OUT/'v51_v52_source.diff').write_text(''.join(''.join(difflib.unified_diff((BEFORE/n).read_text().splitlines(True),(AFTER/n).read_text().splitlines(True),fromfile='v51/'+n,tofile='v52/'+n)) for n in changed))
print(json.dumps(result,indent=2))
assert result['all_pass']
