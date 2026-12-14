"""Bounded deterministic algebra checks, not an economic-model execution."""
from pathlib import Path
import json
import sympy as s
out=Path(__file__).parent
A,B,n,R,Rk,Rb=s.symbols('A B n R Rk Rb', positive=True)
theta,eta,lam,Delta=s.symbols('theta eta lam Delta', positive=True)
nuk,nub,sigma,X,a,c=s.symbols('nuk nub sigma X a c')
checks=[]
def equal(name,left,right):
 residual=s.simplify(left-right);assert residual==0,(name,residual)
 checks.append({'name':name,'status':'pass','residual':str(residual)})
D=A+B-n;Nraw=sigma*(Rk*A+Rb*B-R*D)+X
Nex=sigma*((Rk-R)*A+(Rb-R)*B+R*n)+X
Nnorm=sigma*((Rk-R)*A/n+(Rb-R)*B/n+R)*n+X
V=nuk*A+nub*B+eta*n;L=V+lam*(V-theta*A-Delta*theta*B)
equal('balance-sheet substitution',Rk*A+Rb*B-R*D,(Rk-R)*A+(Rb-R)*B+R*n)
equal('private-position gradient',s.diff(L,A),(1+lam)*nuk-lam*theta)
equal('bond-position gradient',s.diff(L,B),(1+lam)*nub-lam*Delta*theta)
equal('private interior spread',s.solve(s.diff(L,A),nuk)[0],lam*theta/(1+lam))
equal('bond interior spread',s.solve(s.diff(L,B),nub)[0],Delta*lam*theta/(1+lam))
equal('adjusted value using proportional spreads',V.subs(nub,Delta*nuk),nuk*(A+Delta*B)+eta*n)
J=s.symbols('J');phi=eta/(theta-nuk)
equal('capacity solution',s.solve(theta*J-(nuk*J+eta*n),J)[0],phi*n)
equal('optimized marginal value',s.diff((nuk*phi+eta)*n,n),nuk*phi+eta)
equal('one-state linear derivative',s.diff(c*n,n),c)
equal('scaling derivative',s.diff(c*a*n,a),n*c)
equal('exit-continuation factorization',(1-sigma)*n+sigma*c*n,(1-sigma+sigma*c)*n)
equal('aggregation before leverage normalization',Nraw,Nex)
equal('aggregate level-to-growth normalization',Nex,Nnorm)
equal('return sensitivity in levels',s.diff(Nraw,Rk),sigma*A)
equal('return sensitivity relative to old equity',s.diff(Nraw/n,Rk),sigma*A/n)
equal('entrant transfer is not survival weighted',s.diff(Nraw,X),1)
equal('recurring portfolio deposit balance',s.Integer(20)+40-10,50)
equal('recurring portfolio private-return loss',s.Integer(20)*s.Rational(1,100),s.Rational(1,5))
equal('recurring equity-loss fraction',s.Rational(1,5)/10,s.Rational(2,100))
equal('zero-diversion bond capacity weight',s.diff(A+Delta*B,B).subs(Delta,0),0)
# Exact arithmetic witnesses for the inequality orientation; not an optimum proof.
assert ((1+s.Rational(1,2))*s.Rational(1,20)-s.Rational(1,2)*s.Rational(1,2)*s.Rational(2,5))<0
checks.append({'name':'zero-bond corner permits negative Lagrangian gradient','status':'pass','value':'-1/40'})
result={'scope':'local symbolic identities and inequality-orientation witness; not proof of the infinite-horizon optimum, source closure, or human comprehension','sympy_version':s.__version__,'checks':checks,'count':len(checks)}
(out/'ch6_bank_algebra_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'all_pass':True,'limits':result['scope']},indent=2))
