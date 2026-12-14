"""Deterministic shock-algebra checks; no model run or release verdict."""
from pathlib import Path
import hashlib
import json
import sympy as S
r = Path('docs/AIpostdoc/finalBGS/release_2026_10_21')
out = r / 'revisions/recurrence_2026_10_22'
f = r / 'build_evidence/recurrence_exec_v43/source/chapter_7_source_led_archive.tex'
p = f if f.exists() else r / 'source/chapter_7_source_led_archive.tex'
digest = hashlib.sha256(p.read_bytes()).hexdigest()
assert digest == 'a7797cca6c24f9a107993e94a36b1477ffe8b167225e3dc294f0dd7e64549af4'
checks = {}
def zero(x): return S.simplify(x) == 0
def check(name, result):
    checks[name] = bool(result)
    assert checks[name], name
rho, sigma, V = S.symbols('rho sigma V', real=True)
check('AR1_stationary_variance_solves_recursion', zero((V-rho**2*V-sigma**2).subs(V,sigma**2/(1-rho**2))))
rz, rg, c, zprev, gprev, ez, eg = S.symbols('rz rg c zprev gprev ez eg')
z = rz*zprev+ez
g = rg*gprev+eg+c*z
A = S.Matrix([[rz,0],[c*rz,rg]])
B = S.Matrix([[1,0],[c,1]])
state = A*S.Matrix([zprev,gprev])+B*S.Matrix([ez,eg])
check('source_spending_substitution',zero(g-(rg*gprev+c*rz*zprev+c*ez+eg)))
check('two_state_matrix_matches_source',all(zero(x) for x in state-S.Matrix([z,g])))
yaml_g = rg*gprev+eg+c*ez
check('source_minus_yaml_lag_loading',zero(g-yaml_g-c*rz*zprev))
chi, vi, vip, eps, ri, q, bi, ip, ie, kp, km, delta, gam = S.symbols('chi vi vip eps ri q bi ip ie kp km delta gam')
level, levelprev, eta = S.symbols('level levelprev eta')
check('scaled_investment_FOC',zero(((ip+bi*ie)/(1+bi)+q/chi+vi).subs(vi,level/chi)-((ip+bi*ie)/(1+bi)+(q+level)/chi)))
check('scaled_capital_law',zero(((1-delta)/gam*km+(1-(1-delta)/gam)*(ip+chi*vi)).subs(vi,level/chi)-((1-delta)/gam*km+(1-(1-delta)/gam)*(ip+level))))
check('scaled_process',zero((chi*(vi-ri*vip-eps)).subs({vi:level/chi,vip:levelprev/chi,eps:eta/chi})-(level-ri*levelprev-eta)))
check('scaled_innovation_variance',zero(chi**2*sigma**2/chi**2-sigma**2))
check('doubling_units_preserves_contribution',S.Rational(1,2)*2*eps==eps)
r1,r2,a,zz = S.symbols('r1 r2 a zz')
F=S.Matrix([[r1,r2],[1,0]])
char=S.det(a*S.eye(2)-F)
check('companion_characteristic_polynomial',zero(char-(a**2-r1*a-r2)))
check('reciprocal_root_identity',zero(char/a**2-(1-r1*zz-r2*zz**2).subs(zz,1/a)))
check('zero_second_lag_eigenvalues',zero(char.subs(r2,0)-a*(a-r1)))
sz,sg=S.symbols('sz sg',positive=True)
Q=B*S.diag(sz**2,sg**2)*B.T
check('innovation_covariance_loading',Q==S.Matrix([[sz**2,c*sz**2],[c*sz**2,c**2*sz**2+sg**2]]))
check('covariance_positive_determinant',zero(Q.det()-sz**2*sg**2))
half=S.Rational(1,2);quarter=S.Rational(1,4);fifth=S.Rational(1,5)
check('retained_AR1_path',[1,half,half**2]==[1,half,quarter])
check('retained_ARMA_path',[1,half-quarter,half*(half-quarter)]==[1,quarter,S.Rational(1,8)])
check('retained_AR2_path',[1,half,half**2+fifth]==[1,half,S.Rational(9,20)])
record=dict(source=str(p),source_sha256=digest,checks=checks,all_pass=all(checks.values()),scope='Local algebra and teaching arithmetic only; no model evaluation, new calibration, source equivalence, whole-book or human acceptance.')
(out/'ch14_shocks_v43_focused_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
