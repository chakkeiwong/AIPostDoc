"""Check local teaching algebra and preservation, without running BGS."""
from pathlib import Path
import re, json, hashlib, difflib
from collections import Counter
from fractions import Fraction as F
import sympy as s

ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
BEFORE=ROOT/'build_evidence/recurrence_exec_v52/source'
FROZEN=ROOT/'build_evidence/recurrence_exec_v53/source'
AFTER=FROZEN if FROZEN.exists() else ROOT/'source'
NAME='bgs_mathematical_economic_teaching_reconstruction.tex'
bs=chr(92)
old,new=(BEFORE/NAME).read_text(),(AFTER/NAME).read_text()
def split(text):
    a=text.index(bs+'BGSORIGINALPYDSGESTART\n'+bs+'chapter')
    b=text.index(bs+'BGSORIGINALPYDSGEEND',a)
    return text[:a],text[a:b],text[b:]
op,o,os=split(old);np,n,ns=split(new)
checks={'outside_chapter19_unchanged':op==np and os==ns}
for env in ('equation','equation*','align','align*','tabular','tikzpicture','enumerate'):
    pat=re.escape(bs+'begin{'+env+'}')+'.*?'+re.escape(bs+'end{'+env+'}')
    checks[env+'_preserved']=re.findall(pat,o,re.S)==re.findall(pat,n,re.S)
for token in ('label','ref','eqref','cite'):
    pat=re.escape(bs+token+'{')+'[^}]*}'
    checks[token+'_preserved']=re.findall(pat,o)==re.findall(pat,n)
pat=re.escape(bs+'[')+'.*?'+re.escape(bs+']')
checks['all_old_unnumbered_displays_retained']=all(x in re.findall(pat,n,re.S) for x in re.findall(pat,o,re.S))
checks['all_old_decimal_values_retained']=not (Counter(re.findall(r'(?<![A-Za-z])\d+\.\d+',o))-Counter(re.findall(r'(?<![A-Za-z])\d+\.\d+',n)))
z=s.symbols('z',real=True);rho=1/(1+s.exp(-z));g=s.log(rho*(1-rho))
checks['logistic_first']=s.simplify(s.diff(rho,z)-rho*(1-rho))==0
checks['logistic_second']=s.simplify(s.diff(rho,z,2)-rho*(1-rho)*(1-2*rho))==0
checks['log_jacobian_first']=s.simplify(s.diff(g,z)-(1-2*rho))==0
checks['log_jacobian_second']=s.simplify(s.diff(g,z,2)+2*rho*(1-rho))==0
checks['log_jacobian_at_zero']=s.diff(g,z,2).subs(z,0)==-s.Rational(1,2)
a,m,t=s.symbols('a m t',real=True);f=-a*(t-m)**2/2
checks['gaussian_gradient']=s.simplify(s.diff(f,t)+a*(t-m))==0
checks['gaussian_precision']=s.diff(f,t,2)==-a
checks['gaussian_stationary']=s.diff(f,t).subs(t,m)==0
checks['gaussian_standard_deviation']=s.sqrt(s.Rational(1,100))==s.Rational(1,10)
checks['leverage_baseline']=F(4,10)/(F(5,10)-F(3,10))==2
checks['leverage_updated']=F(4,10)/(F(5,10)-F(34,100))==F(5,2)
checks['proposal_variance']=F(1,4)**2*F(1,10)**2==F(625,1000000)
checks['proposal_standard_deviation']=F(1,4)*F(1,10)==F(25,1000)
Ffun=s.Function('f');T=s.Function('T');G=s.Function('g')
checks['scalar_hessian_chain']=s.simplify(s.diff(Ffun(T(z))+G(z),z,2)-(s.Subs(s.diff(Ffun(t),t,2),t,T(z))*s.diff(T(z),z)**2+s.Subs(s.diff(Ffun(t),t),t,T(z))*s.diff(T(z),z,2)+s.diff(G(z),z,2)))==0
cap='paper_appendix_mathematical_issues_reader_chapter.tex'
strip=lambda x:re.sub(re.escape(bs+'Needspace{')+r'\d+'+re.escape(bs+'baselineskip}')+r'\s*','',x)
checks['chapter18_layout_only']=strip((BEFORE/cap).read_text())==strip((AFTER/cap).read_text())
changed=[p.name for p in BEFORE.glob('*.tex') if p.read_bytes()!=(AFTER/p.name).read_bytes()]
checks['only_intended_sources']=sorted(changed)==sorted([NAME,cap])
result={'baseline':str(BEFORE),'candidate':str(AFTER),'source_sha256':hashlib.sha256((AFTER/NAME).read_bytes()).hexdigest(),'checks':checks,'all_pass':all(checks.values()),'chapter19_net_whitespace_words':len(n.split())-len(o.split()),'scope':'Illustrative local derivatives, arithmetic and preservation; no historical numerical execution or posterior correctness/convergence claim.'}
(OUT/'ch19_v53_focused_checks.json').write_text(json.dumps(result,indent=2)+'\n')
(OUT/'v52_v53_source.diff').write_text(''.join(''.join(difflib.unified_diff((BEFORE/name).read_text().splitlines(True),(AFTER/name).read_text().splitlines(True),fromfile='v52/'+name,tofile='v53/'+name)) for name in changed))
print(json.dumps(result,indent=2))
assert result['all_pass']
