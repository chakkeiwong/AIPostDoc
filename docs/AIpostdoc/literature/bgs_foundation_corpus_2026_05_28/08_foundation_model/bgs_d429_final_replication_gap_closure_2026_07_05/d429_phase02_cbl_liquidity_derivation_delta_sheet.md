# D429 Phase 02 CBL / Liquidity Derivation Delta Sheet

Date: 2026-07-05 HKT

## Purpose

This sheet records the allowed evidence basis for the final-surface decision:
what the paper explicitly says about central bank liquidity, what the tracked
restricted active-lambda YAML and Dynare surface implement, and where the
remaining surface ambiguity sits.

## Source-side facts

1. The RES appendix defines bank liquidity as an exogenous emergency injection
   that enters the bank balance sheet and relaxes the incentive compatibility
   constraint.
2. The appendix states that liquidity is lent at zero nominal interest rate.
3. The appendix treats liquidity as a separate AR(1) process in logs and
   explicitly notes that when `\lambda_{CBL}=0`, liquidity injections have no
   effect.
4. The appendix equation sequence shows the bank balance sheet, incentive
   constraint, FOCs, and the liquidity process as distinct objects.
5. The main text describes the estimated `\lambda_{CBL}` as low, meaning the
   fitted liquidity effect is limited even in the published model.

## Tracked restricted active-lambda implementation facts

1. The D285 YAML contains a liquidity equation
   `cbl = rho_cbl*cbl(-1) + e_cbl`.
2. The D285 YAML carries `CBL : 0 + cbl` as an observable mapping.
3. The D285 YAML sets `RCBL : 1/PI` so the nominal liquidity rate is zero in
   the converted accounting convention.
4. The D285 Dynare `.mod` contains the same structural liquidity and bank
   incentive rows, including the `lamb_cbl*cbl` term in the bank supply row.
5. The restricted active-lambda bridge already matches pydsge and Dynare on
   the declared active-lambda surface; this is code-consistency evidence, not
   final-surface authority.

## Meaningful delta

The current frozen evidence supports the following statement:

- liquidity is a paper-primitive and a tracked model object;
- the restricted active-lambda surface uses a concrete package-local liquidity
  process and observable convention;
- the surface still does not certify the full BGS model because the final
  active-CBL/full-54 authority question is separate from the restricted bridge.

## Remaining ambiguity

The open question is not whether liquidity exists in the paper or whether the
restricted bridge contains a liquidity process. The open question is whether the
paper's liquidity channel plus the other BGS-specific deltas are enough to
promote a full final surface beyond the restricted active-lambda reconstruction.
That promotion requires a source-backed active-CBL/full-54 repair or a PI
narrowing decision.

## Current Phase-02 conclusion

Under the quarantine fence, the honest provisional choice is:

- keep the restricted active-lambda paper-shadow as the current surface of
  record;
- treat active-CBL/full-54 as blocked current evidence;
- treat total-CBL or liquidity-coefficient reparameterization as an extension
  hypothesis, not a final surface;
- do not use quarantined D296/D386/D288/report artifacts to overrule the above.
