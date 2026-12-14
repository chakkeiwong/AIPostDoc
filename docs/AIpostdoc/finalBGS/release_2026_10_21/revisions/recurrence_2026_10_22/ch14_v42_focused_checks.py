"""Focused first-order algebra checks; no model evaluation or acceptance claim."""
from pathlib import Path
import hashlib,json
import sympy as S
r=Path('docs/AIpostdoc/finalBGS/release_2026_10_21');out=r/'revisions/recurrence_2026_10_22'
f=r/'build_evidence/recurrence_exec_v42/source/chapter_7_source_led_archive.tex'
p=f if f.exists() else r/'source/chapter_7_source_led_archive.tex'
digest=hashlib.sha256(p.read_bytes()).hexdigest()
assert digest=='4381d18a55ac6f3ba7bd0f5cf44b27b647f0dd7a835ddd49d6e7f8faa8333545'
checks={}
def check(name,expr):
 checks[name]=bool(expr);assert checks[name],name
def zero(expr):return S.simplify(expr)==0
e=S.symbols('e'); bi,g,h,K,I,delta=S.symbols('bi g h K I delta',positive=True)
it,ip,ine,q,v=S.symbols('it ip ine q v')
res=q+(1+bi)*g**2*h*v-g**2*h*(it-ip)+bi*g**2*h*(ine-it)
sol=(ip+bi*ine)/(1+bi)+q/((1+bi)*g**2*h)+v
check('investment_FOC_after_collection',zero(res.subs(it,sol)))
check('investment_lag_lead_weights_sum_to_one',zero(1/(1+bi)+bi/(1+bi)-1))
kt,kprev,vl=S.symbols('kt kprev vl'); ratio=g*S.exp(e*(it-ip))
capital=(1-delta)/g*K*S.exp(e*kprev)+I*S.exp(e*(it+vl))*(1-h*(ratio-g)**2/2)
check('capital_first_derivative_cost_vanishes',zero(S.diff(capital,e).subs(e,0)-((1-delta)/g*K*kprev+I*(it+vl))))
check('capital_steady_shares',zero(((1-delta)/g*K+I-K).subs(I,K*(1-(1-delta)/g))))
alpha,z,ks,l,w,mc=S.symbols('alpha z ks l w mc'); fg=z+alpha*ks+(1-alpha)*l
check('marginal_cost_log_substitution',zero((w-fg+l)-(w-z+alpha*(l-ks))))
check('physical_marginal_product_vs_rental',zero((fg-ks+mc).subs(z,w-mc+alpha*(l-ks))-(w+l-ks)))
psi,U,J,u=S.symbols('psi U J u',positive=True)
check('utilization_elasticity',zero(S.diff(S.log(J*(S.exp(e*u))**(psi/(1-psi))),e).subs(e,0)-psi/(1-psi)*u))
M,H,theta,mu,nu,md,mud,nud,Rd,rd,omega,wn=S.symbols('M H theta mu nu md mud nud Rd rd omega wn')
Hval=1-theta+theta*(1+mu)*nu
Omega=M*S.exp(e*md)*(1-theta+theta*(1+mu*S.exp(e*mud))*nu*S.exp(e*nud))
expected=M*Hval*md+M*theta*nu*((1+mu)*nud+mu*mud)
check('bank_discount_full_product_rule',zero(S.diff(Omega,e).subs(e,0)-expected))
check('net_worth_shadow_normalization',zero(S.diff(S.exp(e*rd)*S.exp(e*wn),e).subs(e,0)-(rd+wn)))
a,b,prob=S.symbols('a b prob')
mean=prob*a+(1-prob)*b
conditional=S.exp(e*rd)*(prob*S.exp(e*a)+(1-prob)*S.exp(e*b))
check('conditional_deposit_first_order',zero(S.diff(conditional,e).subs(e,0)-(rd+mean)))
check('forecast_innovation_conditional_mean_zero',zero(prob*(a-mean)+(1-prob)*(b-mean)))
check('realized_ratio_mean_plus_innovation',zero((-rd+(a-mean)).subs(rd,-mean)-a))
Q,Kb,Qb,Bb,N,Lq,Rk,Rb,RL=S.symbols('Q Kb Qb Bb N Lq Rk Rb RL')
k,b,qp,bqp,n,rk,rb,rl,liq=S.symbols('k b qp bqp n rk rb rl liq')
D=Q*Kb+Qb*Bb-N-Lq
check('all_funding_derivatives_collect_to_deposits',zero(Rd*(-Q*Kb-Qb*Bb+Lq+N)+Rd*D))
# Full first-order surviving wealth about zero central-bank liquidity.
Ak=Q*Kb*S.exp(e*(qp+k)); Ab=Qb*Bb*S.exp(e*(bqp+b)); Nt=N*S.exp(e*n); Lt=e*liq
val=Rk*S.exp(e*rk)*Ak+Rb*S.exp(e*rb)*Ab-Rd*S.exp(e*rd)*(Ak+Ab-Nt-Lt)-RL*S.exp(e*rl)*Lt
expected=(Rk-Rd)*Q*Kb*(qp+k)+Rk*Q*Kb*rk+(Rb-Rd)*Qb*Bb*(bqp+b)+Rb*Qb*Bb*rb-Rd*(Q*Kb+Qb*Bb-N)*rd+Rd*N*n+(Rd-RL)*liq
check('surviving_wealth_full_derivative_zero_liquidity',zero(S.diff(val,e).subs(e,0)-expected))
check('entry_price_quantity_derivative_detrended',zero(S.diff(omega/g*(Ak+Ab),e).subs(e,0)-omega/g*(Q*Kb*(qp+k)+Qb*Bb*(bqp+b))))
beta,sigma=S.symbols('beta sigma',positive=True)
check('yaml_discount_composite',zero(beta*g**(-sigma)*g-beta*g**(1-sigma)))
check('printed_extra_gamma_differs_except_no_growth',zero((bi*g-bi)-bi*(g-1)))
record=dict(source=str(p),source_sha256=digest,checks=checks,all_pass=all(checks.values()),scope='Local deterministic first-order algebra only; not equilibrium, historical-code validation, whole-book correctness or reader acceptance.')
(out/'ch14_linear_v42_focused_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
