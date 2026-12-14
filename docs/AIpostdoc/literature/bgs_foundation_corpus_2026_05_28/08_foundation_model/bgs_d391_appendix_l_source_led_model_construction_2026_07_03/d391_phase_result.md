# D391 Appendix L Source-Led Model Construction Result

Date: 2026-07-03 HKT

Verdict:

```text
D391_APPENDIX_L_SOURCE_CONTRACTS_PARTIAL_STEADY_STATE_OR_OBSERVABLE_BLOCKER
```

## What D391 Closed

D391 converts the D307 no-run Appendix L certificate into a constructive model
contract.  The official Appendix L source supplies a real borrower/private-loan
extension: borrower budget and Euler equations, private-loan pricing, an
expanded bank balance sheet and net-worth law, a private-loan incentive
constraint term, and the new private-loan bank shadow-value equation.

Several steady-state objects are conditionally derivable:

- `RP = RB + ppremium/100`, if `ppremium` follows the benchmark percentage-point
  spread convention;
- `QP = xi / (RP - kappa_p)`;
- `NU_P = betabar * OM * (RP - R)`;
- `lambda_p = NU_P * (1 + MU) / MU`.

These are useful, source-led construction rows for a future seed.

## What Remains Blocking

Exact Appendix L runtime remains blocked because the source/captured-code record
still lacks:

- a private-loan stock or balance-sheet share such as `BBP_Y`;
- source-closed aggregate patient/borrower consumption and labor split equations;
- a measurement-equation route for the Moody's BAA/private-loan spread.  The
  local data file contains `BAASpread`, but the captured YAML still declares
  only the benchmark `GZSpread` spread observable;
- numerical `Theta` and `Gamma` stabilizer choices for borrower debt.

Therefore D391 does not authorize an exact author-equivalent Appendix L
pydsge/Dynare run.

## Next Justified Frontier

The next source-backed step is D392:

1. search/inspect any available author code, data files, notebooks, or
   supplementary records for `BBP_Y`, borrower/private-loan variables, BAA
   spread data, and `Theta`/`Gamma`;
2. if those are absent, create explicit approximation hypothesis nodes for the
   missing contracts before any runtime seed;
3. only after that, draft a package-local Appendix L YAML/Dynare seed with
   nonclaims.

## Nonclaims

D391 does not claim Appendix L posterior replication, Figure L.21 replication,
Table L replication, exact author code recovery, paper error, structural
QE/CBL effect-size validation, or final BGS completion.
