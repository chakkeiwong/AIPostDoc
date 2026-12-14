"""Bounded teaching-algebra checks, not an economic model or acceptance test."""
import json
from pathlib import Path
import sympy as s
out=Path(__file__).with_name('ch4_v83_algebra_checks.json')
checks=[]
def ck(name,expr,scope):
 ok=s.simplify(expr)==0
 checks.append({'name':name,'pass':bool(ok),'residual':str(s.simplify(expr)),'scope':scope})
 assert ok,name
A,B,n,theta,Delta,eta,nu,lam=s.symbols('A B n theta Delta eta nu lam',positive=True)
rk,rb,r=s.symbols('rk rb r')
N=rk*A+rb*B-r*(A+B-n)
ck('funding substitution',N-((rk-r)*A+(rb-r)*B+r*n),'fixed positions and dated returns')
ck('private marginal net worth',s.diff(N,A)-(rk-r),'partial derivative at fixed prices')
ck('own-funds marginal net worth',s.diff(N,n)-r,'fixed portfolio; not optimized bank value')
V=nu*A+Delta*nu*B+eta*n
L=V+lam*(V-theta*A-Delta*theta*B)
ck('private KKT derivative',s.diff(L,A)-((1+lam)*nu-lam*theta),'interior funding branch')
ck('bond KKT derivative',s.diff(L,B)-Delta*((1+lam)*nu-lam*theta),'common relative diversion weight')
ck('capacity surplus',V-theta*(A+Delta*B)-(eta*n-(theta-nu)*(A+Delta*B)),'division subsequently requires theta > nu')
phi=eta/(theta-nu)
ck('optimized marginal value',s.diff((eta+nu*phi)*n,n)-eta*theta/(theta-nu),'coefficients fixed at aggregate state')
ck('multiplier expression', (eta*theta/(theta-nu)).subs(nu,theta*lam/(1+lam))-(1+lam)*eta,'finite nonnegative multiplier')
Q,k,H,Hbar=s.symbols('Q k H Hbar',positive=True)
ck('household purchase derivative',s.diff(Q*H+Q*k*(H-Hbar)**2/2,H)-Q*(1+k*(H-Hbar)),'physical holdings, positive price, source quadratic-cost region')
Pi,P,q1,q0=s.symbols('P1 P0 q1 q0',positive=True)
ck('nominal-real return conversion',Pi/P*(1/Pi+q1)/q0-(1+Pi*q1)/(P*q0),'next-date coupon conversion')
p0,p1,p2=s.symbols('p0 p1 p2',positive=True)
R1=(1+p1)/p0;R2=(1+p2)/p1
ck('two coupon recursion',1/R1+1/(R1*R2)+p2/(R1*R2)-p0,'pathwise identity with terminal value retained')
y=s.symbols('y',positive=True)
ck('consol geometric sum',(1/(1+y))/(1-1/(1+y))-1/y,'positive net yield')
ck('realized holding return',s.Rational(26,20)-s.Rational(13,10),'teaching numbers 20 purchase, 25 resale, one coupon')
ck('reciprocal expectation',s.Rational(1,2)*(1+s.Rational(1,2))-s.Rational(3,4),'two equally likely positive returns')
ck('reciprocal of mean',1/(s.Rational(3,2))-s.Rational(2,3),'different quantity from expectation of reciprocal')
e,x1,x2,Rbar,w=s.symbols('eps x1 x2 Rbar w',real=True)
f=w/(Rbar+e*x1)+(1-w)/(Rbar+e*x2)
g=1/(Rbar+e*(w*x1+(1-w)*x2))
ck('reciprocal constant terms',f.subs(e,0)-g.subs(e,0),'positive reference and small bounded perturbation')
ck('reciprocal linear terms',s.diff(f-g,e).subs(e,0),'termwise first-order comparison; no infinite-sum claim')
x,y,w=s.symbols('x y w',real=True)
nu1,nu2=s.symbols('nu1 nu2',real=True)
EX=w*x+(1-w)*y;EY=w*nu1+(1-w)*nu2
EXY=w*x*nu1+(1-w)*y*nu2
cov=w*(x-EX)*(nu1-EY)+(1-w)*(y-EX)*(nu2-EY)
ck('covariance decomposition',EXY-EX*EY-cov,'finite two-state check of moment identity')
record={'date':'2026-10-24','scope':'deterministic teaching-algebra diagnostic; no model execution or scientific promotion','checks':checks,'all_pass':all(c['pass'] for c in checks)}
out.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'all_pass':record['all_pass'],'output':str(out)}))
