"""Bounded exact algebra checks for manuscript repairs; no model execution."""
import sympy as s

e = s.symbols("e")
checks = []


def zero(name, expression):
    residual = s.simplify(expression)
    assert residual == 0, (name, residual)
    checks.append(name)


K, KB, B, BB, Q, w, g = s.symbols("K KB B BB Q omega gamma", nonzero=True)
k, kb, b, bb, q, qb = s.symbols("k kb b bb q qb")
bank = w/g*(KB*(1+e*q)*(1+e*kb)+Q*BB*(1+e*qb)*(1+e*bb))
total = w/g*(K*(1+e*q)*(1+e*k)+Q*B*(1+e*qb)*(1+e*b))
zero("full-total minus bank entry, including quantity weights",
     s.diff(total-bank,e).subs(e,0)-w/g*(K*k-KB*kb+(K-KB)*q+Q*(B*b-BB*bb+(B-BB)*qb)))
lam, nu, lh, nh = s.symbols("lambda nu lambda_hat nu_hat")
lhs = (lam*(1+e*lh)-nu*(1+e*nh))*(1+e*q)*KB*(1+e*kb)
zero("C71 proportional product weights",s.diff(lhs,e).subs(e,0)-KB*(lam*lh-nu*nh+(lam-nu)*(q+kb)))
bi, curv, v, delta = s.symbols("b_i Spp v_i delta", nonzero=True)
primitive = (1+bi)*g**2*curv*v
zero("investment FOC normalization",primitive/((1+bi)*g**2*curv)-v)
zero("capital loading retains primitive conversion",(1-(1-delta)/g)*primitive-(1-(1-delta)/g)*(1+bi)*g**2*curv*v)
zero("teaching shock difference",s.Rational(25,1000)*(1+s.Rational(99,100))*s.Rational(1,10)-s.Rational(4975,1000000))
R, rb, Gl, gh, tax, blag, qlag = s.symbols("R rb G gh kappa_tau blag qlag")
fiscal = R*(1+e*rb)*Q*(1+e*qlag)*B/g*(1+e*blag)+Gl*(1+e*gh)-tax*B/g*e*blag
zero("fiscal spending sign and tax stock scale",s.diff(fiscal,e).subs(e,0)-(R*Q*B/g*(rb+qlag+blag)+Gl*gh-tax*B/g*blag))
mat, coupon = s.symbols("mat coupon")
bond_residual = R*(1+e*rb)*Q*(1+e*qlag)-coupon-mat*Q*(1+e*qb)
zero("long-bond return derivative",s.diff(bond_residual,e).subs(e,0)/Q-(R*(rb+qlag)-mat*qb))
MC, J, u, j, mc, psip = s.symbols("MC J u j mc Psip")
payoff = MC*(1+e*mc)*((1+e*u)*J*(1+e*j)-psip*e*u)
zero("installed payoff direct-utilization cancellation",s.diff(payoff,e).subs({e:0,psip:J})-MC*J*(mc+j))
beta, theta, rho, mu, lamL, OM, M, RL, nuL, db = s.symbols("beta theta rho mu lamL OM M RL nuL db")
source = (beta*OM*(R-RL)+beta*theta*M*rho*mu*lamL)/(1-beta*theta*M*rho*(1+mu))
zero("source C38 fixed point",source-beta*(OM*(R-RL)+theta*rho*M*((1+mu)*source+mu*lamL)))
hist = db*theta*rho*(mu*lamL+OM*R)/(1-db*theta*rho*(1+mu))
zero("historical liquidity lambda partial",s.diff(hist,lamL)-db*theta*rho*mu/(1-db*theta*rho*(1+mu)))
zero("historical liquidity rho partial",s.diff(hist,rho)-db*theta*(mu*lamL+OM*R)/(1-db*theta*rho*(1+mu))**2)
zero("rho-zero source discriminator",source.subs(rho,0)-beta*OM*(R-RL))
zero("rho-zero historical discriminator",hist.subs(rho,0))
phi, rhoq, gap, gaplag = s.symbols("phi rho_q gap gaplag")
qe = phi/(1-phi)*(1-rhoq)/(1-rho)*(gap-rho*gaplag)
zero("QE phi-zero limit",qe.subs(phi,0))
zero("QE current-and-lag slack limit",qe.subs({gap:0,gaplag:0}))
assert s.simplify(qe.subs(gap,0)) != 0
checks.append("current gap zero alone does not remove lag feedback")
# Exact two-state example: ratio of expectations includes a covariance term.
EM = s.Rational(1,2)*(1+2)
ER = s.Rational(1,2)*(1+3)
EMR = s.Rational(1,2)*(1*1+2*3)
cov = EMR-EM*ER
zero("SDF-weighted return covariance identity",EMR/EM-ER-cov/EM)
assert EMR/EM != ER
checks.append("risky-return expectation cannot replace SDF weighting")
# Zero current errors do not constrain future or inherited receiver errors.
assert (beta*OM*R*s.Symbol("future_return_error")).subs({beta:1,OM:1,R:1,s.Symbol("future_return_error"):1}) == 1
assert (theta/g*(R-RL)*s.Symbol("lag_liquidity_error")).subs({theta:1,g:1,R:2,RL:1,s.Symbol("lag_liquidity_error"):1}) == 1
checks.append("zero-test future-return and lag-liquidity counterexamples")
for name in checks:
    print("PASS:", name)
print(f"{len(checks)} exact algebra and counterexample checks passed. No scientific model was run.")
