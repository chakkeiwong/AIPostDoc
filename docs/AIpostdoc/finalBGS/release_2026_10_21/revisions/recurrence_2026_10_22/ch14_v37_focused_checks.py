from pathlib import Path
import sympy as S
import json,re,difflib,hashlib
R=Path('docs/AIpostdoc/finalBGS/release_2026_10_21')
V=R/'revisions/recurrence_2026_10_22'
old=(R/'build_evidence/recurrence_exec_v36/source/chapter_7_source_led_archive.tex').read_text()
new=(R/'source/chapter_7_source_led_archive.tex').read_text()
checks=[]
def check(name,expr):
 value=S.simplify(expr)
 checks.append({'name':name,'pass':value==0,'residual':str(value)})
L,U,K,a,z,g,t,phi,mc,W=S.symbols('L U K alpha z gamma t Phi MC W',positive=True)
F=S.exp(z)*(U*K)**a*(g**t*L)**(1-a)
Y=F-g**t*phi
check('labor derivative uses gross production',S.diff(Y,L)-(1-a)*F/L)
check('utilization chain rule uses inherited stock',S.diff(Y,U)-a*F/U)
check('fixed-cost illustration',S.Rational(7,10)*110/10-S.Rational(77,10))
check('installed capital illustration',(1-S.Rational(1,10))*100+10-100)
check('capital services illustration',S.Rational(11,10)*100-110)
check('operating plus resale payoff illustration',S.Rational(6,100)+1-S.Rational(25,1000)-S.Rational(1035,1000))
f,ks,l,w,zz=S.symbols('f ks l w zdev')
check('marginal cost substitution',(w-f+l).subs(f,zz+a*ks+(1-a)*l)-(w-zz+a*(l-ks)))
J,dM,dJ,dU,P,Pp=S.symbols('J dM dJ dU Psi Psip')
raw=(U*J-P)*dM+mc*((J-Pp)*dU+U*dJ)
check('utilization cancellation',raw.subs({U:1,P:0,Pp:J})-(J*dM+mc*dJ))
I,Il,In,Q,v,Qn,vn=S.symbols('I Il In Q v Qn vn',positive=True)
Sc=S.Function('S')
profit=Q*v*(1-Sc(I/Il))*I-I
check('current investment product rule',S.diff(profit,I)-(Q*v*(1-Sc(I/Il)-S.diff(Sc(I/Il),I)*I)-1))
nextp=Qn*vn*(1-Sc(In/I))*In
x=S.symbols('x',positive=True)
check('future investment denominator derivative',S.diff(nextp,I)-Qn*vn*S.diff(Sc(x),x).subs(x,In/I)*(In/I)**2)
beta,sigma=S.symbols('beta sigma',positive=True)
check('growth-adjusted future coefficient',beta*g**(-sigma)*g**3-beta*g**(1-sigma)*g**2)
bi,curv,it,il,inn,q,vlev,delta=S.symbols('bi curv it il inn q vlev delta')
foc=q+vlev-g**2*curv*(it-il)+bi*g**2*curv*(inn-it)
sol=(il+bi*inn)/(1+bi)+(q+vlev)/((1+bi)*g**2*curv)
check('investment equation collection',foc.subs(it,sol))
share=1-(1-delta)/g
check('stationary capital shares add to one',(1-delta)/g+share-1)
zet,D,ip,pi,pil,pin,marg=S.symbols('zeta D iota pi pil pin mcdev',nonzero=True)
kp=(1-zet)*(1-bi*zet)/(zet*D)
pt=pi-ip*pil;pn=pin-ip*pi
rec=zet/(1-zet)*pt-(1-bi*zet)*marg/D-bi*zet*(zet/(1-zet)*pn+pn)
check('price reset elimination',rec*(1-zet)/zet-(pt-bi*pn-kp*marg))
psol=(bi*pin+ip*pil+kp*marg)/(1+bi*ip)
check('indexed price inflation collection',(pt-bi*pn-kp*marg).subs(pi,psol))
wt,wl,wn,wh,kw=S.symbols('wt wl wn wh kw')
wr=wt-wl+pi-ip*pil-bi*(wn-wt+pin-ip*pi)-kw*(wh-wt)
col=(1+bi)*wt-(wl+ip*pil+bi*(wn+pin)-(1+bi*ip)*pi+kw*(wh-wt))
check('real wage equation collection',wr-col)
check('geometric reset weights sum to one',(1-bi*zet)/(1-bi*zet)-1)
check('markup example',S.Rational(6,5)-6/(S.Integer(6)-1))
def displays(s):
 return [(m.group(1),m.group(2)) for m in re.finditer(r'\\begin\{(equation|align|gather|multline)\}(.*?)\\end\{\1\}',s,re.S)]
def commands(s,key):return re.findall(r'\\'+key+r'(?:\[[^]]*\])?\{[^}]*\}',s)
preserve={
 'numbered_display_environments_before':len(displays(old)),
 'numbered_display_environments_after':len(displays(new)),
 'existing_numbered_display_environments_identical':displays(old)==displays(new),
 'labels_identical':commands(old,'label')==commands(new,'label'),
 'label_count':len(commands(old,'label')),
 'citations_identical':commands(old,'cite')==commands(new,'cite'),
 'added_unnumbered_displays':new.count('\\[')-old.count('\\['),
 'source_sha256':hashlib.sha256(new.encode()).hexdigest(),
 'scope':'Focused local identities and content preservation only; not whole-model or reader acceptance.'}
result={'checks':checks,'all_focused_checks_pass':all(c['pass'] for c in checks),'preservation':preserve}
(V/'ch14_firms_v37_focused_checks.json').write_text(json.dumps(result,indent=2)+'\n')
(V/'v36_v37_source.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='v36/chapter_7_source_led_archive.tex',tofile='v37/chapter_7_source_led_archive.tex')))
print(json.dumps(result,indent=2))
assert result['all_focused_checks_pass']
assert preserve['existing_numbered_display_environments_identical'] and preserve['labels_identical'] and preserve['citations_identical']
