"""Check local teaching algebra and preservation; no economic model is run."""
from pathlib import Path
import difflib
import hashlib
import json
import re
import sympy as S

release = Path(__file__).resolve().parents[2]
out = Path(__file__).resolve().parent
baseline = release / 'build_evidence/recurrence_exec_v48/source'
frozen = release / 'build_evidence/recurrence_exec_v49/source'
candidate = frozen if frozen.exists() else release / 'source'
checks = {}

def check(name, condition):
    checks[name] = bool(condition)
    assert checks[name], name

def zero(expression):
    return S.simplify(expression) == 0

ak, ab, nw, liq, vk, vb, vn, vl, lk, lb, ll = S.symbols(
    'ak ab nw liq vk vb vn vl lk lb ll')
value = vk*ak+vb*ab+vn*nw+vl*liq
margin = value-lk*ak-lb*ab+ll*liq
capacity = ((vb-lb)*ab+(vl+ll)*liq+vn*nw)/(lk-vk)
check('capacity_satisfies_binding_constraint', zero(margin.subs(ak,capacity)))
check('liquidity_capacity_partial', zero(S.diff(capacity,liq)-(vl+ll)/(lk-vk)))
check('net_worth_capacity_partial', zero(S.diff(capacity,nw)-vn/(lk-vk)))
check('bond_capacity_partial', zero(S.diff(capacity,ab)-(vb-lb)/(lk-vk)))
z, LEV, N, K, Qb, B, lev, n, q, k, qb, b, Y = S.symbols(
    'z LEV N K Qb B lev n q k qb b Y')
path=LEV*(1+z*lev)*N*(1+z*n)-K*(1+z*q)*(1+z*k)-Qb*(1+z*qb)*B*(1+z*b)
expected=LEV*N*(lev+n)-K*(q+k)-Qb*B*(qb+b)
check('cross_multiplied_leverage_product_rule',zero(S.diff(path,z).subs(z,0)-expected))
check('fixed_output_leverage_scaling',zero(expected/Y-(LEV*(N/Y)*(lev+n)-(K/Y)*(q+k)-Qb*(B/Y)*(qb+b))))
gamma, t, raw = S.symbols('gamma t raw', positive=True)
check('lagged_stock_detrending',zero(gamma**(-t)*raw-gamma**(-1)*gamma**(-(t-1))*raw))
c,h,g,rho,mu,lam,Omega,R=S.symbols('c h g rho mu lam Omega R')
helper=c*rho*h/(1-c*rho*g)
check('liquidity_quotient_derivative',zero(S.diff(helper,rho)-c*h/(1-c*rho*g)**2))
full=helper.subs({h:mu*lam+Omega*R,g:1+mu})
check('liquidity_lambda_partial',zero(S.diff(full,lam)-c*rho*mu/(1-c*rho*(1+mu))))
check('zero_persistence_value',full.subs(rho,0)==0)
check('zero_persistence_lambda_partial',S.diff(full,lam).subs(rho,0)==0)
check('zero_persistence_rho_partial',zero(S.diff(full,rho).subs(rho,0)-c*(mu*lam+Omega*R)))
MU=S.Function('MU')(lam); OM=S.Function('OM')(lam); RR=S.Function('RR')(lam)
subs={mu:MU,Omega:OM,R:RR}
total=S.diff(full.subs(subs),lam)
chain=S.diff(full,lam).subs(subs)+sum(S.diff(full,x).subs(subs)*S.diff(f,lam) for x,f in subs.items())
check('liquidity_total_derivative_chain_rule',zero(total-chain))
smooth,phi,spread,lag,other,shock=S.symbols('smooth phi spread lag other shock')
policy=smooth*lag+(1-smooth)*(other-phi*spread)+shock
check('policy_spread_slope_includes_smoothing',zero(S.diff(policy,spread)+(1-smooth)*phi))
check('zero_spread_feedback_removes_direct_channel',S.diff(policy,spread).subs(phi,0)==0)

# Prefix literal TeX commands with a regex escape.
patterns={'labels':r'\\label\{[^}]+\}',
          'citations':r'\\cite[a-zA-Z*]*(?:\[[^\]]*\])*\{[^}]+\}',
          'numbered_displays':r'\\begin\{(equation|align|gather|multline)\}(.*?)\\end\{\1\}'}
changed=[]; diffs=[]; inventories={}
for path in sorted(candidate.glob('*.tex')):
    old=(baseline/path.name).read_text(); new=path.read_text()
    if old==new: continue
    changed.append(path.name); inventories[path.name]={}
    for name,pattern in patterns.items():
        left=re.findall(pattern,old,re.S); right=re.findall(pattern,new,re.S)
        check(path.name+'_'+name+'_preserved',left==right)
        inventories[path.name][name]=len(left)
    inventories[path.name]['net_whitespace_words']=len(new.split())-len(old.split())
    if path.name=='part_iv_candidate_and_evidence_archive.tex':
        marker=chr(92)+'ifdefined'+chr(92)+'bgsrenderdetailedcandidateevidence'
        check('later_technical_record_arm_unchanged',old.split(marker)[1]==new.split(marker)[1])
        chapter_old=old.split(marker)[0]; chapter_new=new.split(marker)[0]
        for key in ['100','170','80','10 to 8','stays at 17','historical YAML hybrid',
                    'risk-premium, TFP, spending','monetary','investment','markup',
                    'divertibility','QE','bond-purchase','liquidity shocks']:
            check('preserve_example_or_addition_'+key,key in ' '.join(chapter_old.split()) and key in ' '.join(chapter_new.split()))
        table_pattern=r'\\begin\{tabular\}.*?\\end\{tabular\}'
        check('all_three_reference_tables_unchanged',re.findall(table_pattern,chapter_old,re.S)==re.findall(table_pattern,chapter_new,re.S))
    if path.name=='part_iv_candidate_and_evidence_route.tex':
        marker=chr(92)+'ifdefined'+chr(92)+'bgsrendercandidateexperiments'
        check('chapter17_arm_unchanged',old.split(marker)[1]==new.split(marker)[1])
        check('chapter15_main_only_reviewed_phrase_changed',old.replace('The difference changes productive capital, rental rates, the capital payoff,','The difference can propagate to productive capital, rental rates, the capital payoff,')==new)
    diffs.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='v48/'+path.name,tofile='v49/'+path.name))
check('only_three_intended_sources_changed',set(changed)=={'part_iv_candidate_and_evidence_archive.tex','part_iv_candidate_and_evidence_route.tex','sme_scene_branches.tex'})
record={'baseline':str(baseline),'candidate':str(candidate),'source_hashes':{n:hashlib.sha256((candidate/n).read_bytes()).hexdigest() for n in changed},'checks':checks,'inventories':inventories,'all_pass':all(checks.values()),'scope':'Named local algebra and source-preservation checks, manually matched to prose; not a full equilibrium, historical run, original-source re-audit or reader acceptance.'}
(out/'ch16_v49_focused_checks.json').write_text(json.dumps(record,indent=2)+chr(10))
(out/'v48_v49_source.diff').write_text(''.join(diffs))
print(json.dumps(record,indent=2))
