# Senior-PI Readout: D244 Active-CBL Model Design

Date: 2026-06-30

D244 found a concrete next candidate, but not final code. The best source-led
candidate is the paper-shadow-omission branch: read the paper's note that the
shadow value of CBL can be omitted as meaning that `NU_CBL` should not be
propagated into the later equilibrium rows. This reconciles the paper's
statement that `lambda_CBL=0` means no direct incentive effect with the
appendix shadow-omission note. It does not automatically remove the lagged CBL
cashflow, CBL state, or CBL observable.

The current YAML does not implement that reading because it uses
`(lamb_cbl+NU_CBL)*cbl`. Therefore any runtime test has to be a package-local
paper-faithful repair candidate with an explicit delta, not a claim that the
source YAML already matches the paper. The no-CBL branch remains robustness
only. Total-coefficient and boundary-aware branches remain design options, but
need prior/equivalence contracts.

Claude reviewed D244 read-only and returned `PASS_WITH_LIMITS`. The important
limit is that paper-shadow-omission is still an interpretive source inference,
not a completed equation-level proof against the YAML implementation. The next
proper step is therefore a package-local code-paper reconciliation/preflight,
not direct runtime or posterior work.
