"""Deterministic algebra for GK19--25 teaching additions; no equilibrium run."""
from pathlib import Path
import json
import sympy as s
Q,q,Sp,Sg,Sh,S,Bp,Bg,Bh,B,N,Dg,Rv,R,Rk,Rb,k,K,h,H,u,beta,up=s.symbols('Q q Sp Sg Sh S Bp Bg Bh B N Dg Rv R Rk Rb k K h H u beta up', positive=True)
Delta,phi=s.symbols('Delta phi',nonnegative=True)
rows=[]
def check(name,left,right):
 residual=s.simplify(left-right)
 assert residual==0,(name,residual)
 rows.append({'name':name,'residual':str(residual),'pass':True})
Dp=Q*Sp+q*Bp-N
check('household safe claims sum to total long market values minus equity',(Dp+Q*Sg+q*Bg).subs({Sp:S-Sg,Bp:B-Bg}),Q*S+q*B-N)
check('public purchase replaces deposits at fixed total supply',s.diff((Q*(S-Sg)+q*(B-Bg)-N),Sg),-Q)
check('reserve-funded earnings cancel safe reserve asset and matched deposit debt',Rk*Q*Sp+Rb*q*Bp+R*Rv-R*(Q*Sp+q*Bp+Rv-N),(Rk-R)*Q*Sp+(Rb-R)*q*Bp+R*N)
check('purchase inequality rearrangement residual',Q*(S-Sg)+Delta*q*(B-Bg)-phi*N,Q*S-(phi*N+Q*Sg+Delta*(q*Bg-q*B)))
check('private purchase frees one value unit',s.diff(phi*N+K+Delta*(H-q*B),K),1)
check('bond purchase frees Delta value units',s.diff(phi*N+K+Delta*(H-q*B),H),Delta)
check('percentage holding cost becomes quadratic real cost',k*(h-H)**2/(2*h)*Q*h,Q*k*(h-H)**2/2)
check('private marginal purchase-plus-holding cost',s.diff(Q*h+Q*k*(h-H)**2/2,h),Q*(1+k*(h-H)))
check('bond marginal purchase-plus-holding cost',s.diff(q*h+q*k*(h-H)**2/2,h),q*(1+k*(h-H)))
check('utility FOC normalization',beta*up*Q*Rk/(u*Q),beta*up*Rk/u)
l1,l2,o1,o2,x1,x2,prob=s.symbols('l1 l2 o1 o2 x1 x2 prob')
e=prob*l1*x1+(1-prob)*l2*x2
nu=prob*l1*o1*x1+(1-prob)*l2*o2*x2
check('two-state household/bank valuation decomposition',nu,e+prob*l1*(o1-1)*x1+(1-prob)*l2*(o2-1)*x2)
check('household-adjusted capacity rearrangement',Q*(S-Sh-Sg)+Delta*q*(B-Bh-Bg)-phi*N,Q*(S-Sh)-(phi*N+Q*Sg+Delta*q*Bg-Delta*q*(B-Bh)))
eh=s.symbols('eh')
check('household demand slope',s.diff(H+eh/k,eh),1/k)
check('bank residual holding response to household excess value',s.diff(S-Sg-(H+eh/k),eh),-1/k)
check('private purchase toy load',80+s.Rational(1,2)*60-((80-20)+s.Rational(1,2)*60),20)
check('bond purchase toy load',80+s.Rational(1,2)*60-(80+s.Rational(1,2)*(60-20)),10)
check('earlier120 supply allocation before',80+40+0,120)
check('earlier120 supply allocation after',80+20+20,120)
check('offset example bank holding unchanged',-20-(-20),0)
check('large curvature bound tends to zero',s.limit(H/k,k,s.oo),0)
check('small curvature bound tends to zero',s.limit(k*H,k,0,dir='+'),0)
out=Path(__file__).with_name('ch6_policy_algebra_checks.json')
out.write_text(json.dumps({'scope':'local deterministic identities and bounds only; no source-release or equilibrium acceptance','checks':rows},indent=2)+'\n')
print(f'{len(rows)} local deterministic checks pass')
