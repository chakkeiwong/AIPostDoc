"""Local closure algebra and teaching arithmetic; no scientific model run."""
from pathlib import Path
import hashlib,json
import sympy as S
r=Path('docs/AIpostdoc/finalBGS/release_2026_10_21');o=r/'revisions/recurrence_2026_10_22'
f=r/'build_evidence/recurrence_exec_v44/source/chapter_7_source_led_archive.tex'
p=f if f.exists() else r/'source/chapter_7_source_led_archive.tex'
h=hashlib.sha256(p.read_bytes()).hexdigest()
assert h=='66f5bf859799d2e34b06501fe1ba880b216d09e59aa7cc5ec1c5b9096b7b2a56'
checks={}
def zero(x):return S.simplify(x)==0
def check(n,x):
 checks[n]=bool(x);assert checks[n],n
Y,gam=S.symbols('Y gam',positive=True);t=S.symbols('t',integer=True);y,yp=S.symbols('y yp',real=True)
loglevel=lambda date,dev:S.log(Y)+date*S.log(gam)+dev/100
check('exact_log_growth_decomposition',zero(100*(loglevel(t,y)-loglevel(t-1,yp))-(100*S.log(gam)+y-yp)))
g=S.symbols('g',real=True)
check('net_trend_matches_log_trend_at_first_order',S.series(100*S.log(1+g/100),g,0,2).removeO()==g)
check('constant_deviation_no_growth_effect',zero((y-yp).subs(yp,y)))
A,lev,K,B,Qb,N,nk,nb,nn,Rk,Rb,R,db,Om=S.symbols('A lev K B Qb N nk nb nn Rk Rb R db Om')
check('deposit_and_equity_sum_to_assets',zero(A/lev+A*(1-1/lev)-A))
ratio=(Rb-R)/(Rk-R)
lk=(nk*K+nb*Qb*B+nn*N)/(K+ratio*Qb*B);lb=ratio*lk
check('binding_incentive_constraint_substitution',zero(lk*K+lb*Qb*B-(nk*K+nb*Qb*B+nn*N)))
check('risk_shadow_ratio_from_historical_helpers',zero((db*Om*(Rb-R))/(db*Om*(Rk-R))-ratio))
mu=nk/(lk-nk)
check('multiplier_FOC_rearrangement',zero(nk*(1+mu)-lk*mu))
phi=S.Rational(1,2);rho=S.Rational(1,2);persist=S.Rational(3,4)
coef=(1-persist)*phi/((1-phi)*(1-rho));gap=S.Rational(1,100)
x0=coef*gap;x1=persist*x0+coef*(-rho*gap);x2=persist*x1
check('QE_feedback_coefficient',coef==S.Rational(1,2))
check('QE_binding_date_share',x0==S.Rational(1,200))
check('QE_post_spell_negative_feedback',coef*(-rho*gap)==-S.Rational(1,400))
check('QE_post_spell_positive_position',x1==S.Rational(1,800))
check('QE_share_percentage_conversion',100*x1==S.Rational(1,8))
check('QE_decay_after_gap_memory_ends',x2==S.Rational(3,3200))
# Concrete full-rank ensemble checks verify conformability and centering algebra.
X=S.Matrix([[1,2,4,5],[2,1,3,6],[0,1,2,4]])
Z=S.Matrix([[1,2,3,4],[2,1,4,2]])
one=S.ones(4,1);XC=X-X*one*one.T/4;ZC=Z-Z*one*one.T/4
check('anomaly_columns_sum_to_zero',XC*one==S.zeros(3,1) and ZC*one==S.zeros(2,1))
check('sample_covariance_normalization_cancels',(XC*ZC.T/3)*(ZC*ZC.T/3).inv()==XC*ZC.T*(ZC*ZC.T).inv())
obs=S.Matrix([2,3]);update=XC*ZC.T*(ZC*ZC.T).inv()*(obs*one.T-Z)
check('ensemble_update_has_state_ensemble_shape',update.shape==X.shape)
C=S.eye(4)-one*one.T/4
check('centering_rank_is_J_minus_one',C.rank()==3)
Zbad=S.Matrix([[1,2,3,4],[2,4,6,8]])
check('J_greater_than_m_does_not_imply_full_rank',(Zbad*C).rank()==1 and Zbad.cols>Zbad.rows)
record=dict(source=str(p),source_sha256=h,checks=checks,all_pass=all(checks.values()),scope='Local algebra and illustrative arithmetic; no BGS equilibrium, filter run, empirical evidence, whole-book or human acceptance.')
(o/'ch14_closure_v44_focused_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
