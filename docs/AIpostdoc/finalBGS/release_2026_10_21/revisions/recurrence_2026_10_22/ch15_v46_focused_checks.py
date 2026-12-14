"""Check Chapter 15's local expansions, without running an economic model."""
from pathlib import Path
import difflib
import hashlib
import json
import re
import sympy as S

release = Path(__file__).resolve().parents[2]
out = Path(__file__).resolve().parent
baseline = release / 'build_evidence/recurrence_exec_v45/source'
frozen = release / 'build_evidence/recurrence_exec_v46/source'
candidate = frozen if frozen.exists() else release / 'source'
checks = {}

def check(name, condition):
    checks[name] = bool(condition)
    assert checks[name], name

def zero(expression):
    return S.simplify(expression) == 0

r, m, z = S.symbols('r m z')
check('conditional_Euler_first_order',
      S.diff((1+z*r)*(1+z*m)-1,z).subs(z,0) == r+m)
M, H, dM, dH = S.symbols('M H dM dH')
check('discount_factor_product_rule',
      S.diff((M+z*dM)*(H+z*dH),z).subs(z,0) == H*dM+M*dH)
check('forward_dated_sign_difference', S.Rational(2,100)-(-S.Rational(2,100)) == S.Rational(4,100))
check('entrant_next_date_levels_and_change',
      (S.Rational(1,10)*100,S.Rational(1,10)*80,S.Rational(1,10)*170,S.Rational(1,10)*(-20))
      == (10,8,17,-2))
delta,gamma,b,curv,v,klag,inv = S.symbols('delta gamma b curv v klag inv')
weight=1-(1-delta)/gamma
A=(1-delta)/gamma*klag+weight*inv+weight*(1+b)*gamma**2*curv*v
B=(1-delta)/gamma*klag+weight*inv+weight*gamma**2*curv*v
check('investment_subtraction_fixed_states',zero(A-B-weight*b*gamma**2*curv*v))
params={delta:S.Rational(25,1000),gamma:1,b:S.Rational(99,100),curv:1,v:S.Rational(1,10),klag:0,inv:0}
check('investment_illustration', (A.subs(params),B.subs(params),(A-B).subs(params))
      == (S.Rational(4975,1000000),S.Rational(25,10000),S.Rational(2475,1000000)))
c,rho,prev,eps = S.symbols('c rho prev eps',nonzero=True)
check('rescaled_disturbance_process',zero(c*(rho*prev+eps)-(rho*(c*prev)+c*eps)))
C=S.diag(c,1); Sigma=S.Matrix([[S.Symbol('s11'),S.Symbol('s12')],[S.Symbol('s12'),S.Symbol('s22')]])
check('innovation_covariance_rescaling',
      C*Sigma*C.T == S.Matrix([[c*c*Sigma[0,0],c*Sigma[0,1]],[c*Sigma[1,0],Sigma[1,1]]]))
q=S.symbols('q',positive=True)
check('bond_realized_and_forward_returns',
      S.Rational(4,100)+S.Rational(96,100)*S.Rational(101,100)==S.Rational(10096,10000)
      and 1/S.Rational(101,100)==S.Rational(100,101))
check('bond_forward_linearization',S.diff(1/q,q).subs(q,1)==-1)
L,Y,dL,dY=S.symbols('L Y dL dY',positive=True)
share_derivative=S.diff((L+z*dL)/(Y+z*dY),z).subs(z,0)
check('zero_liquidity_quotient_rule',zero(share_derivative.subs(L,0)-dL/Y))
check('liquidity_unit_residual',S.Rational(2,100)-500*S.Rational(2,100)==-S.Rational(998,100))
a,b0,x=S.symbols('a b0 x')
check('fixed_point_collection',zero((x-b0-a*x).subs(x,b0/(1-a))))
for horizon in (1,2,5):
    terminal=S.Symbol('terminal'); rec=terminal
    for _ in range(horizon): rec=b0+a*rec
    check(f'finite_forward_iteration_H{horizon}',zero(rec-(b0*sum(a**j for j in range(horizon))+a**horizon*terminal)))
MC,J,U,dmc,dj,du,psi,psip=S.symbols('MC J U dmc dj du psi psip')
dA=dmc*(U*J-psi)+MC*(J*du+U*dj-psip*du)
check('utilization_envelope_at_reference',
      zero(dA.subs({U:1,psi:0,psip:J})-(J*dmc+MC*dj)))
F,K,alpha,f,k=S.symbols('F K alpha f k',positive=True)
Jpath=alpha*F*(1+z*f)/(K*(1+z*k))
check('marginal_product_proportional_derivative',zero(S.diff(Jpath,z).subs(z,0)/(alpha*F/K)-(f-k)))
check('gross_net_output_example',90*S.Rational(1,100)/100==S.Rational(9,1000))

changed=[]; diffs=[]; inventories={}
for path in sorted(candidate.glob('*.tex')):
    old=(baseline/path.name).read_text(); new=path.read_text()
    if old==new: continue
    changed.append(path.name)
    inventories[path.name]={}
    patterns={'labels':r'\\label\{[^}]+\}',
              'citations':r'\\cite[a-zA-Z*]*(?:\[[^\]]*\])*\{[^}]+\}',
              'numbered_displays':r'\\begin\{(equation|align|gather|multline)\}(.*?)\\end\{\1\}'}
    for name,pattern in patterns.items():
        left=re.findall(pattern,old,re.S); right=re.findall(pattern,new,re.S)
        check(path.name+'_'+name+'_preserved',left==right)
        inventories[path.name][name]=len(left)
    if path.name=='part_iv_candidate_and_evidence_route.tex':
        marker=r'\ifdefined\bgsrendercandidateexperiments'
        check('chapter17_arm_unchanged',old.split(marker)[1]==new.split(marker)[1])
    inventories[path.name]['net_whitespace_words']=len(new.split())-len(old.split())
    diffs.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='v45/'+path.name,tofile='v46/'+path.name))
check('only_two_intended_sources_changed',set(changed)=={'part_iv_candidate_and_evidence_route.tex','sme_scene_branches.tex'})
record={'baseline':str(baseline),'candidate':str(candidate),
        'source_hashes':{n:hashlib.sha256((candidate/n).read_bytes()).hexdigest() for n in changed},
        'checks':checks,'inventories':inventories,'all_pass':all(checks.values()),
        'scope':'Local algebra, illustration arithmetic and source preservation only. No equilibrium, historical computation, whole-book correctness or reader acceptance is established.'}
(out/'ch15_v46_focused_checks.json').write_text(json.dumps(record,indent=2)+'\n')
(out/'v45_v46_source.diff').write_text(''.join(diffs))
print(json.dumps(record,indent=2))
