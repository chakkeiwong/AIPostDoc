from pathlib import Path
import hashlib,json,math,re
import sympy as S
r=Path('docs/AIpostdoc/finalBGS/release_2026_10_21');o=r/'revisions/recurrence_2026_10_22';f=r/'build_evidence/recurrence_exec_v39/source/chapter_7_source_led_archive.tex';p=f if f.exists() else r/'source/chapter_7_source_led_archive.tex';s=p.read_text();digest=hashlib.sha256(p.read_bytes()).hexdigest();assert digest=='ec8f2de72f2f5cf5d6180dd6b28ff998432f8d2f2f78e4e4692fbdcdebae77ec'
checks={}
def check(name,test):checks[name]=bool(test);assert checks[name],name
check('maximum_log_coordinates',all(abs(math.log(max(floor,shadow)/steady)-max(math.log(floor/steady),math.log(shadow/steady)))<1e-14 for floor,shadow,steady in [(1.001,.998,1.01),(1.001,1.015,1.01),(1.001,1.001,1.01)]))
check('illustrative_binding_rate',max(1.001,.998)==1.001 and math.log(.998/1.01)<math.log(1.001/1.01)<0)
check('illustrative_spell_signs',all(x<0 for x in [-.003,-.001]) and .002>=0)
e,a,b,c,d,w=S.symbols('e a b c d w',real=True)
check('gap_growth_log_derivative',S.simplify(S.diff(S.log(S.exp(e*(a-b))/S.exp(e*(c-d))),e).subs(e,0)-(a-b-c+d))==0)
check('expected_spread_first_order',S.simplify(S.diff(S.log(w*S.exp(e*a)+(1-w)*S.exp(e*b))-e*c,e).subs(e,0)-(w*a+(1-w)*b-c))==0)
check('multiplicative_policy_factor',S.diff(S.exp(e*a),e).subs(e,0)==a)
check('qe_annual_gdp_example',abs(20/(4*100)-.05)<1e-15 and abs(20/100-.2)<1e-15)
xi,kappa,Q,Qold,B,gamma,G,kt=S.symbols('xi kappa Q Qold B gamma G kt',positive=True)
check('bond_payoff_cancels_acquisition_price',S.simplify((xi+kappa*Q)/Qold*Qold*B-(xi+kappa*Q)*B)==0)
check('bond_example',abs(.02+.98*1.01-1.0098)<1e-15)
check('one_period_bond_limit',S.simplify(((xi+kappa*Q)/Qold).subs(kappa,0)-xi/Qold)==0)
rb,qprev,bprev,g,q,bnow=S.symbols('rb qprev bprev g q bnow',real=True);R=S.symbols('R',positive=True)
res=Q*B*S.exp(e*(q+bnow))-G*S.exp(e*g)-R*Q*B/gamma*S.exp(e*(rb+qprev+bprev))+kt*B/gamma*(S.exp(e*bprev)-1)
expected=Q*B*(q+bnow)-G*g-R*Q*B/gamma*(rb+qprev+bprev)+kt*B/gamma*bprev
check('fiscal_budget_differential',S.simplify(S.diff(res,e).subs(e,0)-expected)==0)
U,K,u,k,ap,a0=S.symbols('U K u k ap a0');cost=(a0+ap*U*(S.exp(e*u)-1))*K/gamma*S.exp(e*k)
check('zero_steady_utilization_product',S.simplify(S.diff(cost,e).subs({e:0,a0:0})-ap*U*K/gamma*u)==0)
Kb,Kh,kb,kh,x=S.symbols('Kb Kh kb kh x');clearing=K*S.exp(e*k)-Kb*S.exp(e*kb)-Kh*S.exp(e*kh)-e*K*x
check('asset_clearing_deviation',S.simplify(S.diff(clearing,e).subs(e,0)/K-(k-Kb/K*kb-Kh/K*kh-x))==0)
check('zero_position_price_output_derivative',S.simplify(S.diff(e*x*S.exp(e*q)/S.exp(e*g),e).subs(e,0)-x)==0)
d=dict(source=str(p),source_sha256=digest,checks=checks,all_pass=all(checks.values()),scope='Added local algebra and illustrations only; no model run or whole-book correctness claim.')
(o/'ch14_policy_v39_focused_checks.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
p=o/'ch14_policy_v39_preservation.json';d=json.loads(p.read_text());d['display_environments_preserved']=d.pop('numbered_display_environments_preserved');d['numbered_display_environments_preserved']=len(re.findall(r'\\begin\{(?:equation|align|gather|multline)\}',s));p.write_text(json.dumps(d,indent=2)+'\n')
