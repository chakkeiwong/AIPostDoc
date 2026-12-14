"""Local coupon/return/expectation/yield identities; no economic-model execution."""
from pathlib import Path
import json,sympy as s
p0,p1,p2,p3,q0,q1,P0,P1,r1,r2,r3,g,y,P,xbar=s.symbols('p0 p1 p2 p3 q0 q1 P0 P1 r1 r2 r3 g y P xbar',positive=True)
eps,x1,x2,w=s.symbols('eps x1 x2 w');rows=[]
def check(name,left,right):
 residual=s.simplify(left-right);assert residual==0,(name,residual)
 rows.append({'name':name,'residual':str(residual),'pass':True})
check('nominal/real return conversion',P1/P0*(1/P1+q1)/q0,(1+P1*q1)/(P0*q0))
check('one-step price recursion',(1+p1)/r1,1/r1+p1/r1)
check('two-step price recursion',(1+(1+p2)/r2)/r1,1/r1+1/(r1*r2)+p2/(r1*r2))
check('three-step price recursion',(1+(1+(1+p3)/r3)/r2)/r1,1/r1+1/(r1*r2)+1/(r1*r2*r3)+p3/(r1*r2*r3))
check('finite identity telescopes using realized prices',(1/r1+1/(r1*r2)+p2/(r1*r2)).subs({r1:(1+p1)/p0,r2:(1+p2)/p1}),p0)
check('expectation of reciprocal example',s.Rational(1,2)*(1+s.Rational(1,2)),s.Rational(3,4))
check('reciprocal expectation example',1/(s.Rational(1,2)*(1+2)),s.Rational(2,3))
check('positive difference of expectation examples',s.Rational(3,4)-s.Rational(2,3),s.Rational(1,12))
f=w/(xbar+eps*x1)+(1-w)/(xbar+eps*x2);h=1/(xbar+eps*(w*x1+(1-w)*x2))
check('constant Taylor terms agree',f.subs(eps,0),h.subs(eps,0))
check('first Taylor derivatives agree',s.diff(f,eps).subs(eps,0),s.diff(h,eps).subs(eps,0))
check('geometric consol sum',1/(1+y)/(1-1/(1+y)),1/y)
check('inverse-price yield derivative',s.diff(1/P,P),-1/P**2)
check('20 price implies5percent',1/s.Integer(20),s.Rational(5,100))
check('25 price implies4percent',1/s.Integer(25),s.Rational(4,100))
check('price gain plus coupon yields30percent net',(1+s.Integer(25))/20-1,s.Rational(30,100))
root=(1+s.sqrt(1+4*P))/(2*P)
check('positive two-coupon quadratic root',P*root**2-root-1,0)
for r in [s.Rational(102,100)*s.Rational(104,100),s.Rational(104,100)]:
 price=1/r+1/r**2
 check(f'two-coupon yield recovery gross{r}',root.subs(P,price),r)
rounded=[]
for r,expected in [(1.02*1.04,1.831),(1.04,1.886)]:
 price=1/r+1/r**2;assert round(price,3)==expected
 rounded.append({'gross_rate':r,'price':price,'price_3dp':expected,'yield':r-1})
Path(__file__).with_name('ch6_yield_algebra_checks.json').write_text(json.dumps({'scope':'local identities and two-state finite-product Taylor check; no infinite-sum convergence proof or equilibrium run','checks':rows,'toy_prices':rounded},indent=2)+'\n');print(f'{len(rows)} local yield checks and2 rounded prices pass')
