"""Local teaching algebra and Taylor checks; no equilibrium model execution."""
from pathlib import Path
import json,hashlib
import sympy as s
checks=[]
def ck(name,expr,scope):
 r=s.simplify(expr);ok=r==0
 checks.append({'name':name,'pass':bool(ok),'residual':str(r),'scope':scope});assert ok,name
I,Ib,Q,k=s.symbols('I Ibar Q k',positive=True)
obj=Q*I-I-k*(I-Ib)**2/2
sol=Ib+(Q-1)/k
ck('interior stationarity',s.diff(obj,I).subs(I,sol),'concave quadratic, positive curvature')
ck('strict concavity',s.diff(obj,I,2)+k,'global derivative; I>=0 then projects stationary point onto feasible set')
ck('corner marginal gain',s.diff(obj,I).subs(I,0)-(Q-1+k*Ib),'nonpositive gain iff Q<=1-k Ibar')
ck('normal-investment example',sol.subs({Ib:5,Q:s.Rational(105,100),k:s.Rational(1,4)})-s.Rational(26,5),'teaching values, not calibration')
ck('corner threshold example',(1-k*Ib).subs({Ib:5,k:s.Rational(1,4)})+s.Rational(1,4),'positive prices remain interior for this particular example')
C,Cm,h,L,sc,sl=s.symbols('C Cm h L sigma_c sigma_l',positive=True)
X=C-h*Cm;E=s.exp((sc-1)*L**(1+sl)/(1+sl));U=(X**(1-sc)*E-1)/(1-sc)
ck('marginal consumption utility',s.diff(U,C)-X**(-sc)*E,'external habit, positive X and sigma_c!=1; continuous limit stated separately')
ck('labor utility derivative',s.diff(U,L)+X**(1-sc)*E*L**sl,'consumption and aggregate habit fixed')
ck('household MRS wage',-s.diff(U,L)/s.diff(U,C)-X*L**sl,'MRS wage; market wage markup is not inserted')
e,c,cm,H,Cb=s.symbols('eps c cm H Cbar',real=True)
Xeps=Cb*s.exp(e*c)-H*Cb*s.exp(e*cm)
ck('habit log derivative',s.diff(s.log(Xeps),e).subs(e,0)-(c-H*cm)/(1-H),'H<1 and positive Cbar')
mm,r1,r2,p=s.symbols('mnext r1 r2 prob',real=True)
exact=p*s.exp(e*(mm+r1))+(1-p)*s.exp(e*(mm+r2))
ck('Euler constant term',exact.subs(e,0)-1,'finite two-state illustration')
ck('Euler first derivative',s.diff(exact,e).subs(e,0)-mm-p*r1-(1-p)*r2,'differentiate expectation of exponential; no exact log-expectation interchange')
cp,lp,l,rd,WLC=s.symbols('cnext lnext l rd WLC')
A=sc/(1-H);B=(sc-1)*WLC/(1-H)
ct=(H*cm+cp)/(1+H)+(B*(l-lp)-rd)/(A*(1+H))
ck('consumption collection',( -A*c+A*H*cm+B*l-(-A*cp+A*H*c+B*lp)-rd).subs(c,ct),'linear Euler with future habit tied to current consumption')
J,Jm,Jp,v,vp=s.symbols('J Jm Jp v vp',positive=True);S=s.Function('S')
g=J/Jm;gp=Jp/J
ck('current installation derivative',s.diff(s.exp(v)*(1-S(J/Jm))*J,J)-s.exp(v)*(1-S(J/Jm)-(J/Jm)*s.Subs(s.Derivative(S(s.Symbol('u')),s.Symbol('u')),s.Symbol('u'),J/Jm)),'generic differentiable S, product and chain rules')
# Substitution into an independent local quadratic is sufficient for the first-order curvature coefficients.
gamma,curv,x,y=s.symbols('gamma curvature x y',positive=True)
g0=gamma*s.exp(e*x);g1=gamma*s.exp(e*y)
Sc=lambda z:curv*(z-gamma)**2/2
f=s.exp(e*v)*(1-Sc(g0)-g0*curv*(g0-gamma))
f1=s.exp(e*vp)*g1**2*curv*(g1-gamma)
ck('current installation linear coefficient',s.diff(f,e).subs(e,0)-(v-gamma**2*curv*x),'local Taylor curvature at gamma; S and S-prime zero')
ck('next installation linear coefficient',s.diff(f1,e).subs(e,0)-gamma**3*curv*y,'future efficiency multiplies zero baseline derivative')
ck('next-period quotient derivative',s.diff(Jp/J,J)+Jp/J**2,'adjacent investment choices held fixed')
z=s.Symbol('z');nextG=s.exp(vp)*(1-S(Jp/J))*Jp
next_expected=s.exp(vp)*(Jp/J)**2*s.Subs(s.Derivative(S(z),z),z,Jp/J)
ck('next installation double negative',s.diff(nextG,J)-next_expected,'generic differentiable S')
b,q,vi,il,inn,ii=s.symbols('b q vi il inext i')
iout=(il+b*inn+(q+vi)/(gamma**2*curv))/(1+b)
ck('solved investment equation',(q+vi-gamma**2*curv*((ii-il)-b*(inn-ii))).subs(ii,iout),'b=beta gamma^(1-sigma), positive curvature')
a1,a2=s.symbols('a1 a2',positive=True);psi=a2/(a1+a2)
ck('utilization curvature ratio',(1-psi)/psi-a1/a2,'positive first and second derivatives')
ck('service units illustration',s.Rational(101,100)*100-101,'fixed100 machines; utilization1.01')
delta,kp,ip,vi=s.symbols('delta kp ip vi')
chi=1-(1-delta)/gamma
Kt=gamma*s.exp(e*kp);Kold=s.exp(e*k);Ib0=gamma-(1-delta)
level=(1-delta)*Kold+Ib0*s.exp(e*(ip+vi))
ck('accumulation weights',s.diff(level,e).subs(e,0)/gamma-((1-delta)*k/gamma+chi*(ip+vi)),'balanced-growth normalization, positive investment when gamma>1-delta')
xi,bp,pi,pin,mc=s.symbols('xi b pi pin mc')
reset=xi*pi/(1-xi)-(1-bp*xi)*mc-bp*xi*(xi*pin/(1-xi)+pin)
collected=pi-bp*pin-(1-xi)*(1-bp*xi)*mc/xi
ck('Calvo collection',reset*(1-xi)/xi-collected,'0<xi<1 and b xi<1; common-cost local constant-markup branch')
io,pil,kap,shock=s.symbols('iota pil kappa shock')
ck('indexed inflation collection',(pi-io*pil)-bp*(pin-io*pi)-kap*mc-shock-((1+bp*io)*pi-io*pil-bp*pin-kap*mc-shock),'expected next indexed inflation contains -iota current inflation')
beta,kap,m0,m1,m2,pi3=s.symbols('beta kappa m0 m1 m2 pi3')
pi2=beta*pi3+kap*m2;pi1=beta*pi2+kap*m1;pi0=beta*pi1+kap*m0
ck('finite forward inflation recursion',pi0-(kap*(m0+beta*m1+beta**2*m2)+beta**3*pi3),'three-date iteration; infinite version additionally requires vanishing terminal term and convergence')
R=Path(__file__).resolve().parents[2];files=['source/sme_scene_macro.tex','source/parts_ii_iii_causal_reader_route.tex']
rec={'date':'2026-10-24','scope':'bounded teaching-algebra diagnostic, not economic model execution, full source verification or acceptance','candidate':'recurrence_exec_v86','source_hashes':{f:hashlib.sha256((R/f).read_bytes()).hexdigest() for f in files},'checks':checks,'all_pass':all(x['pass'] for x in checks)}
out=Path(__file__).with_name('ch5_v86_algebra_checks.json');out.write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps({'checks':len(checks),'all_pass':rec['all_pass'],'output':str(out)}))
