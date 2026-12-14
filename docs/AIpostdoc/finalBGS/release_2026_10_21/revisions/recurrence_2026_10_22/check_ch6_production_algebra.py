"""Local algebra diagnostics for GK production exposition; no model solve."""
from pathlib import Path
import json,sympy as s
rows=[]
def eq(name,a,b):
 d=s.simplify(a-b);assert d==0,(name,d);rows.append({'name':name,'residual':str(d),'pass':True})
A,K,L,Pm,alpha,W,Z=s.symbols('A K L Pm alpha W Z',positive=True)
Y=A*K**alpha*L**(1-alpha)
eq('labor marginal payment',s.diff(Pm*Y,L),Pm*(1-alpha)*Y/L)
eq('capital marginal payment',s.diff(Pm*Y,K),Pm*alpha*Y/K)
eq('capital residual after wages',Pm*Y-Pm*(1-alpha)*Y,Pm*alpha*Y)
eq('zero residual after both factor payments',Pm*Y-Pm*(1-alpha)*Y-Pm*alpha*Y,0)
xi1,xi2,delta,z1,z2,q1=s.symbols('xi1 xi2 delta z1 z2 q1')
eq('quality multiplies rental and resale',xi1*z1+(1-delta)*xi1*q1,xi1*(z1+(1-delta)*q1))
eq('second dated rental cash flow',xi1*(1-delta)*xi2*z2,(1-delta)*xi1*xi2*z2)
I,Im,Ip,Q,beta=s.symbols('I Im Ip Q beta',positive=True);f=s.Function('f')
cur=(1+f(I/Im))*I;nxt=(1+f(Ip/I))*Ip
fp=lambda x:s.Subs(s.Derivative(f(s.Symbol('z')),s.Symbol('z')),s.Symbol('z'),x).doit()
eq('current investment cost derivative',s.diff(cur,I),1+f(I/Im)+(I/Im)*fp(I/Im))
eq('future denominator derivative',s.diff(nxt,I),-(Ip/I)**2*fp(Ip/I))
eq('complete two-date investment FOC',s.diff(Q*I-cur-beta*nxt,I),Q-1-f(I/Im)-(I/Im)*fp(I/Im)+beta*(Ip/I)**2*fp(Ip/I))
eq('zero adjustment cost benchmark',s.diff(Q*I-I-beta*Ip,I),Q-1)
p,P,mc,eps,Yf,Yagg=s.symbols('p P mc eps Yf Yagg',positive=True)
profit=(p/P-mc)*(p/P)**(-eps)*Yagg
rhs=(1-eps)/p*(p/P-eps/(eps-1)*mc)*(p/P)**(-eps)*Yagg
eq('Calvo price profit derivative',s.diff(profit,p),rhs)
eq('markup algebra',eps/(eps-1),1/(1-1/eps))
eq('CES inverse demand substitution',P*((p/P)**(-eps))**(-1/eps),p)
x,y=s.symbols('x y',positive=True);eta=s.Rational(3,4);F=((x**eta+y**eta)/2)**(1/eta)
eq('two-variety CES functional derivative with mass weight',s.diff(F,x),s.Rational(1,2)*(F/x)**(1-eta))
priceintegral=s.symbols('priceintegral',positive=True)
eq('dual expenditure rearrangement',P**eps*Yagg*P**(1-eps),P*Yagg)
mu=s.symbols('mu',positive=True)
eq('reset FOC after demand substitution',s.expand((p/P-mu*mc)*(p/P)**(-eps)*Yagg*p**eps),p*P**(eps-1)*Yagg-mu*mc*P**eps*Yagg)
eq('flexible reset price',mu*(mc*P**eps*Yagg)/(P**(eps-1)*Yagg),mu*mc*P)
a,b,c,d,w=s.symbols('a b c d w',positive=True)
eq('two-state weighted reset FOC',((w*b+(1-w)*d)/(w*a+(1-w)*c))*(w*a+(1-w)*c)-(w*b+(1-w)*d),0)
Rk,Rb,R,Qo,qo,So,Bo,ts,tb,Dnew,Qnew,qnew,Snew,Bnew=s.symbols('Rk Rb R Qo qo So Bo ts tb Dnew Qnew qnew Snew Bnew')
phi=ts*Qo*So+tb*qo*Bo
remit=Rk*Qo*So+Rb*qo*Bo+(Qnew*Snew+qnew*Bnew)-Qnew*Snew-qnew*Bnew-R*(Qo*So+qo*Bo)-phi
eq('public funding cancellation',remit,(Rk-R-ts)*Qo*So+(Rb-R-tb)*qo*Bo)
u,chi,nu=s.symbols('u chi nu',positive=True)
eq('labor supply demand substitution',u*Pm*(1-alpha)*Y/L/Pm,u*(1-alpha)*Y/L)
S=I+(1-delta)*K
eq('dated claims versus productive capital',xi1*S,xi1*(I+(1-delta)*K))
t,z=s.symbols('t z');e=s.symbols('e',positive=True)
eq('relative-price power derivative',s.diff((1+t*z)**(1-e),t).subs(t,0),(1-e)*z)
eq('dispersion power derivative',s.diff((1+t*z)**(-e),t).subs(t,0),-e*z)
# A two-variety CES-normalized perturbation verifies zero first derivative directly.
p1=1+t;p2=1-t;Pidx=((p1**(-3)+p2**(-3))/2)**s.Rational(-1,3)
D=((p1/Pidx)**(-4)+(p2/Pidx)**(-4))/2
eq('normalized price dispersion benchmark',D.subs(t,0),1)
eq('normalized price dispersion first derivative',s.diff(D,t).subs(t,0),0)
H,kappa,cap,price=s.symbols('H kappa cap price')
eq('holding cost zero marginal at capacity',s.diff(price*kappa*(H-cap)**2/2,H).subs(H,cap),0)
out=Path(__file__).with_name('ch6_production_algebra_checks.json');out.write_text(json.dumps({'scope':'Local identities and limiting comparisons only; no economic-model execution or equilibrium validation','checks':rows,'passed':len(rows)},indent=2)+'\n');print(len(rows),'local production algebra checks passed')
