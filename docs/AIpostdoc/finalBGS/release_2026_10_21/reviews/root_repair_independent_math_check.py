"""Independent, bounded algebra checks of root-owned manuscript repairs.

This script was written from primitive relations during independent review;
it does not import the implementer's verification module. It is a diagnostic,
not a full manuscript/source/DSGE correctness test.
"""
from pathlib import Path
import hashlib
import json
import platform
import sys
import time

import sympy as s

started = time.perf_counter()
release = Path(__file__).resolve().parents[1]
checks = []


def check(name, actual, expected, assumption):
    residual = s.simplify(actual - expected)
    assert residual == 0, (name, residual)
    checks.append({"name": name, "residual": str(residual), "assumption": assumption})


# Differentiate nominal Calvo profit, then collect the reset/price-index rows.
P, Pa, MC, Y, eps = s.symbols("P Pa MC Y eps", positive=True)
demand = Y * (P / Pa) ** (-eps)
markup_error = s.diff((P - MC) * demand, P) * (-P / (eps - 1))
check("Calvo markup-error FOC", markup_error,
      demand * (P - eps * MC / (eps - 1)), "eps>1; common nominal MC; fixed aggregate prices")
beta, theta, xi, b, chi, iota = s.symbols("beta theta xi b chi iota")
pi, pim, pip, mc = s.symbols("pi pim pip mc")
x, xp = theta*pi/(1-theta), theta*pip/(1-theta)
reset = x-(1-beta*theta)*mc-beta*theta*(xp+pip)
check("Calvo NKPC collection", reset*(1-theta)/theta,
      pi-beta*pip-(1-theta)*(1-beta*theta)*mc/theta, "0<theta<1; deterministic zero-inflation expansion")
d, dp = pi-iota*pim, pip-iota*pi
indexed = xi*d/(1-xi)-(1-b*xi)*chi*mc-b*xi*(xi*dp/(1-xi)+dp)
check("Indexed NKPC no-shock collection", indexed*(1-xi)/xi,
      (1+b*iota)*pi-iota*pim-b*pip-(1-xi)*(1-b*xi)*chi*mc/xi,
      "0<xi<1; shock is a separately introduced contribution")

# Habit is external to the household. The MRS uses the household wage.
C, Cm, h, L, sc, sl = s.symbols("C Cm h L sc sl", positive=True)
X = C-h*Cm
utility = (X**(1-sc)*s.exp((sc-1)*L**(1+sl)/(1+sl))-1)/(1-sc)
uc = s.diff(utility,C)
check("External-habit marginal utility",uc,
      X**(-sc)*s.exp((sc-1)*L**(1+sl)/(1+sl)),"X>0; sc!=1; lagged aggregate habit fixed")
check("Household MRS wage", -s.diff(utility,L)/uc, X*L**sl,
      "Household MRS; market wage includes a separate union markup")
H, c, cm, cp, ell, ellp, WLC, rd = s.symbols("H c cm cp ell ellp WLC rd")
mt = -sc*(c-H*cm)/(1-H)+(sc-1)*WLC*ell/(1-H)
mtp = -sc*(cp-H*c)/(1-H)+(sc-1)*WLC*ellp/(1-H)
csolved = s.solve(mt-mtp-rd,c)[0]
check("Habit consumption collection",csolved,
      (H*cm+cp)/(1+H)+(sc-1)*WLC*(ell-ellp)/(sc*(1+H))-(1-H)*rd/(sc*(1+H)),
      "WLC=household-MRS wage*L/C; |H|<1; positive sc")

# Both investment dates arise by differentiating effective installed units.
I, Im, Ip, gamma, curvature, q, v = s.symbols("I Im Ip gamma curvature q v", positive=True)
S = lambda z: curvature*(z-gamma)**2/2
current = s.diff((1-S(I/Im))*I,I)
future = s.diff((1-S(Ip/I))*Ip,I)
check("Current raw-growth investment derivative",current,
      1-S(I/Im)-s.diff(S(I/Im),I)*I,"S is local quadratic at gamma")
check("Future investment denominator derivative",future,
      curvature*(Ip/I-gamma)*(Ip/I)**2,"future numerator Ip fixed")
z = s.symbols("z")
check("Raw-growth curvature coefficient",
      s.diff((curvature*(z-gamma)*z).subs(z,gamma*s.exp(v)),v).subs(v,0),
      gamma**2*curvature,"v is log growth deviation; S'(gamma)=0")
iv, im, ip, qv, vv = s.symbols("iv im ip qv vv")
investment = s.solve(qv+vv-gamma**2*curvature*((iv-im)-b*(ip-iv)),iv)[0]
check("Investment collection",investment,
      (im+b*ip)/(1+b)+(qv+vv)/((1+b)*gamma**2*curvature),"b=beta*gamma^(1-sc); primitive vv")

# Accounting and the private bank's interior constrained portfolio.
Ak, Ab, N, D, Li, Rk, Rb, Rd, RL = s.symbols("Ak Ab N D Li Rk Rb Rd RL")
nw = Rk*Ak+Rb*Ab-Rd*(Ak+Ab-N-Li)-RL*Li
check("Liquidity-funded net-worth collection",nw,
      (Rk-Rd)*Ak+(Rb-Rd)*Ab+Rd*N+(Rd-RL)*Li,"real funding units and payoff-date returns")
nuk,nub,eta,lam,div,Delta=s.symbols("nuk nub eta lam div Delta")
value=nuk*Ak+nub*Ab+eta*N
lagrangian=value+lam*(value-div*Ak-Delta*div*Ab)
check("Interior capital FOC",s.diff(lagrangian,Ak),(1+lam)*nuk-lam*div,
      "positions interior; coefficients fixed for atomistic bank")
check("Interior bond FOC",s.diff(lagrangian,Ab),(1+lam)*nub-lam*Delta*div,
      "positions interior; positive finite optimized continuation")
check("Adjusted leverage binding identity",
      (value-div*Ak-Delta*div*Ab).subs(nub,Delta*nuk),
      eta*N-(div-nuk)*(Ak+Delta*Ab),"eta>0; div-nuk>0 before division")

# The two liquidity targets are independently solved, not declared equivalent.
nu,Omega,R,mu,rho,M,lamL,by=s.symbols("nu Omega R mu rho M lamL by")
literal=s.solve(nu-beta*Omega*(Rd-RL)-beta*theta*M*rho*((1+mu)*nu+mu*lamL),nu)[0]
check("Literal C.38 fixed point",literal,
      (beta*Omega*(Rd-RL)+beta*theta*M*rho*mu*lamL)/(1-beta*theta*M*rho*(1+mu)),
      "nonzero denominator; terminal sum additionally needs multiplier modulus<1")
yaml=s.solve(nu-by*theta*rho*((1+mu)*nu+mu*lamL+Omega*R),nu)[0]
check("Recovered YAML fixed point",yaml,
      by*theta*rho*(mu*lamL+Omega*R)/(1-by*theta*rho*(1+mu)),
      "by=beta*gamma^(-sc); source-derived formula is a distinct target")

# Fixed costs, rate coordinates, hard cap, and ensemble dimensions/moments.
Phi,Ynet,alpha,k,l,a,w=s.symbols("Phi Ynet alpha k l a w")
phi=(Ynet+Phi)/Ynet
check("Gross-versus-net output coefficient",Ynet/(Ynet+Phi),1/phi,
      "fixed cost has zero differential; positive steady output")
check("Marginal-cost input expression",w-(a+alpha*k+(1-alpha)*l)+l,
      w-a+alpha*(l-k),"gross-output log derivative used")
r,Rbar,Rmin=s.symbols("r Rbar Rmin",positive=True)
check("Net-rate measurement Jacobian",s.diff(Rbar*s.exp(r)-1,r).subs(r,0),Rbar,
      "r=log(R/Rbar), quarterly decimal net rate")
check("Gross floor converted to deviation",Rbar*s.exp(s.log(Rmin/Rbar)),Rmin,
      "positive Rbar and Rmin")
for purchase,spread,household,bank in [(0,4,40,80),(20,2,20,80),(40,0,0,80)]:
    check(f"Hard-cap allocation G={purchase}",s.Integer(bank+household+purchase),s.Integer(120),
          "price normalized to one; capacity80; household demand10*spread")
    assert household==10*spread and bank<=80 and spread*(80-bank)==0

# For independent measurement noise, stochastic member innovations supply the
# K R K' covariance term that an unperturbed member update would omit.
Pvar,Rvar,hobs=s.symbols("Pvar Rvar hobs",positive=True)
gain=Pvar*hobs/(hobs**2*Pvar+Rvar)
posterior_var=(1-gain*hobs)**2*Pvar+gain**2*Rvar
check("Scalar stochastic-EnKF population covariance",posterior_var,
      Pvar-Pvar**2*hobs**2/(hobs**2*Pvar+Rvar),
      "linear scalar observation; independent zero-mean measurement noise; population moments")

names=["concept_first_frontmatter.tex","concept_first_part_i.tex",
       "parts_ii_iii_causal_reader_route.tex","chapter_7_reader_route.tex",
       "chapter_8_appendix_family_derivations.tex","mathematical_teaching_bridge.tex"]
source_hashes={str(release/"source"/name):hashlib.sha256((release/"source"/name).read_bytes()).hexdigest() for name in names}
record={"reviewer":"math_plan_review","status":"all bounded algebra checks pass",
        "date":"2026-10-21","checks":checks,"source_sha256":source_hashes,
        "python":platform.python_version(),"sympy":s.__version__,"device":"CPU; no GPU framework imported",
        "command":" ".join(sys.argv),"elapsed_seconds":time.perf_counter()-started,
        "limits":["No parent verification script imported or reused","Checks do not parse all displayed manuscript algebra",
                  "No full stochastic model, source truth, rendering, independent-reader acceptance or release certification"]}
out=Path(__file__).with_name("root_repair_independent_math_checks.json")
out.write_text(json.dumps(record,indent=2)+"\n")
print(f"{len(checks)} independent exact checks passed; wrote {out}")
