from pathlib import Path
import sympy as S
import json,re,difflib,hashlib
R=Path('docs/AIpostdoc/finalBGS/release_2026_10_21'); V=R/'revisions/recurrence_2026_10_22'
old=(R/'build_evidence/recurrence_exec_v37/source/chapter_7_source_led_archive.tex').read_text();new=(R/'source/chapter_7_source_led_archive.tex').read_text()
checks=[]
def check(name,expr):
 r=S.simplify(expr);checks.append({'name':name,'pass':r==0,'residual':str(r)})
b,th,lam0,lam1=S.symbols('beta theta Lambda0 Lambda1',positive=True)
for j in [0,1,4]:
 lj=S.symbols('LambdaTail',positive=True)
 check(f'exit-tail reindex j={j}',(1-th)*th**(j+1)*b**(j+2)*lj/lam0-b*th*lam1/lam0*((1-th)*th**j*b**(j+1)*lj/lam1))
check('exit probabilities sum for theta<1',(1-th)/(1-th)-1)
mu,nk,nb,nn,nL,lk,lb,lL,A,B,N,L=S.symbols('mu nk nb nn nL lk lb lL A B N L')
rels={nk:lk*mu/(1+mu),nb:lb*mu/(1+mu)}
check('capital FOC value ratio',(nk/(lk-nk)-mu).subs(rels))
check('bond coefficient cancellation',(nk*(nb-lb)/(lk-nk)+nb).subs(rels))
check('reduced net-worth coefficient',(nk*nn/(lk-nk)+nn-(1+mu)*nn).subs(rels))
check('reduced liquidity coefficient',(nk*(nL+lL)/(lk-nk)+nL-((1+mu)*nL+mu*lL)).subs(rels))
Vn=(1+mu)*nn*N+((1+mu)*nL+mu*lL)*L
check('Bellman wealth grouping',(1-th)*N+th*Vn-(((1-th)+th*(1+mu)*nn)*N+th*((1+mu)*nL+mu*lL)*L))
rk,rb,rd,rl=S.symbols('rk rb rd rl')
check('funding substitution',rk*A+rb*B-rd*(A+B-N-L)-rl*L-((rk-rd)*A+(rb-rd)*B+(rd-rl)*L+rd*N))
check('illustrative binding asset value',30/(S.Rational(4,10)-S.Rational(1,10))-100)
check('illustrative banker value',S.Rational(1,10)*100+30-S.Rational(4,10)*100)
check('illustrative multiplier FOC',S.Rational(4,10)*S.Rational(1,3)/(1+S.Rational(1,3))-S.Rational(1,10))
check('illustrative deposit balance',100-30-70)
check('household discount limit',(1-th)+th*S.Integer(1)-1)
def displays(s):return [(m.group(1),m.group(2)) for m in re.finditer(r'\\begin\{(equation|align|gather|multline)\}(.*?)\\end\{\1\}',s,re.S)]
def com(s,k):return re.findall(r'\\'+k+r'(?:\[[^]]*\])?\{[^}]*\}',s)
preserve={'numbered_display_environments_before':len(displays(old)),'numbered_display_environments_after':len(displays(new)),'existing_numbered_displays_identical':displays(old)==displays(new),'labels_identical':com(old,'label')==com(new,'label'),'citations_identical':com(old,'cite')==com(new,'cite'),'added_unnumbered_displays':new.count('\\[')-old.count('\\['),'source_sha256':hashlib.sha256(new.encode()).hexdigest()}
result={'focused_checks':checks,'all_checks_pass':all(c['pass'] for c in checks),'preservation':preserve,'limits':'Local algebra and preservation; not source-wide or reader acceptance.'}
(V/'ch14_banks_v38_focused_checks.json').write_text(json.dumps(result,indent=2)+'\n')
(V/'v37_v38_source.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='v37/chapter_7_source_led_archive.tex',tofile='v38/chapter_7_source_led_archive.tex')))
print(json.dumps(result,indent=2))
assert result['all_checks_pass'] and preserve['existing_numbered_displays_identical'] and preserve['labels_identical'] and preserve['citations_identical']
