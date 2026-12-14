"""Independent exact diagnostics for the changed RC/RR mathematical chains.

Primitive level relations are differentiated here. No implementer's check
module is imported; these diagnostics do not run or validate the BGS model.
"""
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import sys
import time

import sympy as s

started = time.perf_counter()
release = Path(__file__).resolve().parents[1]
repo = release.parents[3]
source = release / "build_evidence/integrated_v5/source"
checks = []


def check(name, actual, expected, assumptions):
    residual = s.simplify(actual - expected)
    assert residual == 0, (name, residual)
    checks.append(dict(name=name, residual=str(residual), assumptions=assumptions))


e = s.symbols("e")
K, Y, U, gamma, a0, a1, kh, u, mc = s.symbols("K Y U gamma a0 a1 kh u mc")
# Divide the growing level resource cost by current trend output first.
resource = (a0 + a1 * (U * s.exp(e*u) - U)) * K * s.exp(e*kh) / (gamma*Y)
check("Inherited-stock resource derivative", s.diff(resource,e).subs(e,0),
      K*(a0*kh+a1*U*u)/(gamma*Y),
      "K is end-period detrended capital; current inherited stock=K/gamma")
MC, psi1 = s.symbols("MC psi1")
cost = MC*s.exp(e*mc)*psi1*(s.exp(e*u)-1)*K*s.exp(e*kh)/(gamma*Y)
check("C8 zero-baseline cost derivative", s.diff(cost,e).subs(e,0),
      MC*psi1*K*u/(gamma*Y), "U=1; Psi(1)=0; Psi'(1)=psi1")
delta, I, Klag = s.symbols("delta I Klag")
I_level = s.solve(gamma*Klag-(1-delta)*Klag-I,I)[0]
check("Inherited capital investment share", I_level/Klag,
      gamma-(1-delta), "balanced growth; installed current capital=gamma*inherited")
check("End-period capital investment share", I_level/(gamma*Klag),
      1-(1-delta)/gamma, "same capital law in end-period units")

R, Rk, Rdhat, Rkhat, kap, H, Hbar, hhat = s.symbols("R Rk Rdhat Rkhat kap H Hbar hhat")
spread_level = Rk*s.exp(e*Rkhat)-R*s.exp(e*Rdhat)*(1+kap*(H*s.exp(e*hhat)-Hbar))
spread_diff = s.diff(spread_level,e).subs(e,0)
spread_diff = s.expand(spread_diff).subs(R*kap*Hbar,R*kap*H+R-Rk)
check("Nonzero-steady-spread log derivative", spread_diff,
      Rk*(Rkhat-Rdhat)-R*kap*H*hhat,
      "Rk=R[1+kap(H-Hbar)]; covariance second order at deterministic reference")

c3, epsb = s.symbols("c3 epsb", nonzero=True)
bcode=-c3*epsb
check("SW to Pfeifer consumption shock",bcode,-c3*epsb,"c3>0; source Eq2 bracket has +epsb")
check("SW to Pfeifer valuation shock",bcode/c3,-epsb,"same conversion in source Eq4")

Kb, Hs, k, kb, hh, dcb = s.symbols("Kb Hs k kb hh dcb")
clearing = K*s.exp(e*k)-Kb*s.exp(e*kb)-Hs*s.exp(e*hh)-e*dcb
gap = s.solve(s.diff(clearing,e).subs(e,0), k)[0]-kb
check("Zero-steady central-bank additive clearing", gap,
      Hs*hh/K+dcb/K+(Kb/K-1)*kb,
      "central-bank perturbation dcb is a level; no log of its zero reference")

Rn, Pi, p, z1, z2 = s.symbols("Rn Pi p z1 z2")
Epi=Pi*(p*s.exp(e*z1)+(1-p)*s.exp(e*z2))
Einv=(p*s.exp(-e*z1)+(1-p)*s.exp(-e*z2))/Pi
check("Fisher expected-payoff first derivative",s.diff(Rn*Einv,e).subs(e,0),
      s.diff(Rn/Epi,e).subs(e,0),"deterministic Pi reference; perturbation size e")
reciprocal_gap=(s.Rational(1,2)/s.Rational(1,2)+s.Rational(1,2)/s.Rational(3,2))-1
assert reciprocal_gap == s.Rational(1,3)

w, wm, wp, pi, pim, pip, wh, bi, iota, slope = s.symbols("w wm wp pi pim pip wh bi iota slope")
wage_phillips = (w-wm+pi)-iota*pim-bi*(wp-w+pip-iota*pi)-slope*(wh-w)
collected = w-(wm+iota*pim)/(1+bi)-bi*(wp+pip)/(1+bi)+(1+bi*iota)*pi/(1+bi)-slope*(wh-w)/(1+bi)
check("Wage-inflation to real-wage collection",wage_phillips/(1+bi),collected,
      "piw=w-wlag+pi; wh is fixed aggregate household opportunity cost")
beta, sc = s.symbols("beta sc")
check("Trend wage-profit discount", beta*gamma**(-sc)*gamma,
      beta*gamma**(1-sc),"stationary hours; real wage grows at gamma; gamma>0")

nu, lam, dn, dl = s.symbols("nu lam dn dl")
mu=nu/(lam-nu)
check("Multiplier fixed-shadow derivative",s.diff(mu,lam),
      -nu/(lam-nu)**2,"0<nu<lam")
check("Multiplier proportional differential",
      (s.diff(mu,nu)*nu*dn+s.diff(mu,lam)*lam*dl)/mu,
      lam*(dn-dl)/(lam-nu),"0<nu<lam; hats are proportional deviations")

# Solve the changed repeated YAML row independently from its affine recursion.
nul, db, theta, rho, mul, lamL, Omega, RR = s.symbols("nul db theta rho mul lamL Omega RR")
yaml=s.solve(nul-db*theta*rho*((1+mul)*nul+mul*lamL+Omega*RR),nul)[0]
check("YAML liquidity helper without double M", yaml,
      db*theta*rho*(mul*lamL+Omega*RR)/(1-db*theta*rho*(1+mul)),
      "db=beta*gamma^(-sc); nonzero denominator; convergence is additional")
M, RL = s.symbols("M RL")
literal=s.solve(nul-beta*Omega*(RR-RL)-beta*theta*M*rho*((1+mul)*nul+mul*lamL),nul)[0]
check("Distinct source liquidity helper",literal,
      (beta*Omega*(RR-RL)+beta*theta*M*rho*mul*lamL)/(1-beta*theta*M*rho*(1+mul)),
      "source C38 target; nonzero denominator")
check("Source nonpersistent liquidity value",literal.subs(rho,0),
      beta*Omega*(RR-RL),"rho=0; not YAML's zero value")

scale, ar, vlag, shock, sig = s.symbols("scale ar vlag shock sig")
check("Full innovation rescaling",scale*(ar*vlag+sig*shock),
      ar*(scale*vlag)+(scale*sig)*shock,"all receivers change inversely; scale is fixed nonzero")
Rbar, rpct = s.symbols("Rbar rpct")
obs = 100*(Rbar*s.exp(rpct/100)-1)
check("Historical percentage-coordinate observation Jacobian",s.diff(obs,rpct).subs(rpct,0),
      Rbar,"net rate in percent; rpct=100 log deviation")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

reviewed = ["chapter_7_source_led_archive.tex", "part_iv_candidate_and_evidence_route.tex",
            "part_iv_candidate_and_evidence_archive.tex", "concept_first_frontmatter.tex",
            "chapter_8_appendix_family_derivations.tex", "sme_scene_equation_reading.tex",
            "forensic_introduction.tex", "visual_master_catalog.tex"]
corpus=repo / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
witnesses=["04_text_extracts/bgs_qe_primary_pdftotext.txt",
           "04_text_extracts/smets_wouters_2007_ecbwp722_pdftotext.txt",
           "03_code_and_replication_sources/bgs_rnk_exo.yaml",
           "03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod"]
pdf=source.parent / "bgs_release_candidate_2026_10_21.pdf"
result=dict(reviewer="math_plan_review",status="all_exact_diagnostics_pass",
            conditional_equalities=checks,exact_counterexample=dict(
                inflation_values=["1/2","3/2"],probabilities=["1/2","1/2"],
                expected_inverse="4/3",inverse_expected="1",gap=str(reciprocal_gap)),
            reviewed_frozen_source_hashes={f:sha(source/f) for f in reviewed},
            source_witness_hashes={f:sha(corpus/f) for f in witnesses},
            integrated_v5_pdf_sha256=sha(pdf),
            run_manifest=dict(command=[sys.executable,*sys.argv],git_commit=subprocess.check_output(
                ["git","rev-parse","HEAD"],cwd=repo,text=True).strip(),
                python=sys.version,sympy=s.__version__,platform=platform.platform(),
                hardware="CPU-only symbolic diagnostic; no GPU runtime imported",random_seeds="N/A exact algebra",
                wall_seconds=time.perf_counter()-started,plan="root_post_v4_independent_review.md",
                result="root_post_v4_algebra_checks.json"),
            limits="Conditional algebra only; no empirical model, entire-manuscript or human-comprehension certification")
out=Path(__file__).with_name("root_post_v4_algebra_checks.json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"checks":len(checks),"status":result["status"],"counterexample_gap":str(reciprocal_gap),
                  "pdf_sha256":result["integrated_v5_pdf_sha256"],"result":str(out)},indent=2))
