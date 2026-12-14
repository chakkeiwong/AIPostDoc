from pathlib import Path
import sympy as s,json
checks=[]
def eq(name,expr):
 residual=s.simplify(s.expand_log(expr,force=True));assert residual==0,(name,residual)
 checks.append({'name':name,'residual':str(residual),'passed':True})
Y,yi,zeta,price=s.symbols('Y yi zeta price',positive=True);G=s.Function('G');x=s.symbols('x',positive=True)
eq('variety aggregator derivative',s.diff(G(yi/Y),yi)-s.Subs(s.diff(G(x),x),x,yi/Y)/Y)
eq('aggregate denominator derivative',s.diff(G(yi/Y),Y)+s.Subs(s.diff(G(x),x),x,yi/Y)*yi/Y**2)
J,gp,gpp=s.symbols('J gp gpp',nonzero=True)
eq('multiplier elimination',(zeta*gp/Y)/(zeta*J/Y)-gp/J)
eq('implicit inverse demand derivative',gpp*(J/gpp)-J)
eq('zero profit scaling',zeta*J-(zeta*J/Y)*Y)
eps=s.symbols('eps',positive=True);a=(eps-1)/eps
Gs=x**a
eq('CES marginal normalization',s.diff(Gs,x)*x-a*Gs)
eq('CES relative price',s.diff(Gs,x)/a-x**(-1/eps))
al,L,K,W,R,A,T,MC,P,F=s.symbols('alpha L K W R A T MC P F',positive=True)
prod=A*K**al*(T*L)**(1-al)-T*F
mpl=s.diff(prod,L);mpk=s.diff(prod,K)
eq('labor marginal product gross output',mpl-(1-al)*(prod+T*F)/L)
eq('capital marginal product gross output',mpk-al*(prod+T*F)/K)
eq('fixed cost has zero input derivative',s.diff(-T*F,L)+s.diff(-T*F,K))
eq('factor FOC division',mpk/mpl-al/(1-al)*L/K)
ratio=al/(1-al)*W/R
# Compare positive expressions via logs to avoid branch-ambiguous symbolic powers.
mc_from_foc=W/((1-al)*A*ratio**al*T**(1-al))
mc_formula=al**(-al)*(1-al)**(-(1-al))*W**(1-al)*R**al*T**(-(1-al))/A
eq('unit cost substitution log identity',s.log(mc_from_foc)-s.log(mc_formula))
wr,rr,kt,lt,tech=s.symbols('w r k l tech')
eq('unit cost and MPL identities',(1-al)*wr+al*(wr+lt-kt)-tech-(wr-al*(kt-lt)-tech))
eq('markup opposite marginal cost',(al*(kt-lt)+tech-wr)+((1-al)*wr+al*(wr+lt-kt)-tech))
Ks,Wr,Rr=s.symbols('Ks Wr Rr',positive=True)
eq('stationary factor ratio trend cancellation',(Rr*P)/(Wr*P*T)-al/(1-al)*L/(Ks*T)-(Rr/Wr-al/(1-al)*L/Ks)/T)
eq('detrended MPL', (1-al)*A*((Ks*T)/L)**al*T**(1-al)/T-(1-al)*A*(Ks/L)**al)
eq('log MPL decomposition',s.log(s.exp(tech)*(Ks/L)**al)-(tech+al*(s.log(Ks)-s.log(L))))
result={'role':'local deterministic algebra checks; not model execution or proof of reader comprehension','checks':checks}
out=Path(__file__).with_name('ch7_firms_algebra_checks.json');out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'passed':len(checks),'file':str(out)}))
