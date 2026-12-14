# D430 Appendix I--L Same-Object Lane Certificate

Date: 2026-07-05 HKT

Verdict:

```text
D430_APPENDIX_I_L_PUBLIC_SAME_OBJECT_ARTIFACTS_ABSENT_PACKAGE_LOCAL_DIAGNOSTICS_SEPARATED
```

D430 audits Appendix I, Appendix J, Appendix K, and Appendix L after the D429
restricted-submission close. The key distinction is now explicit:

- public same-object appendix artifacts found by the D430 route audit: `0` for
  Appendix I, J, K, and L;
- package-local diagnostic artifacts: present for all four lanes;
- same-object replication: not certified for any of the four lanes.

Package-local candidates, curvature checks, clouds, and bounded sampler-smoke
files are useful diagnostics. They do not satisfy the appendix-object identity
contract unless they provide the required same-variant model, sample window,
posterior/draw object, extraction route, and published table/figure output
route.

## Lane Results

### Appendix I

Published objects: Tables I.2--I.3, Figure I.9, and Figure I.10.

Required same-object route: an endogenous-QE model with estimated
`\phi_{qeb}` and `\phi_{qek}`, the matching posterior draws or mode, and
same-variant table, counterfactual, and endogenous-asset-purchase
decomposition outputs.

D430 classification:

```text
same_object_route_constructible_next_posterior_output_blocked
```

Evidence: D304 identifies the missing same-variant posterior and output route.
D309/D311/D341/D353 show package-local finite seeds, curvature diagnostics,
candidate continuation, and source-root projection, but D353 still reports a
local pre-sampler cloud blocker and no posterior/covariance/sampler/table or
figure replication. D430 finds no public source same-object Appendix I
artifact.

### Appendix J

Published objects: Tables J.4--J.5 and Figures J.11--J.12.

Required same-object route: a pre-crisis no-balance-sheet-shock/no-`\lambda`
model, a preserved 2008Q2/2008Q3 endpoint decision, the matching posterior
object, and same-endpoint table/IRF output.

D430 classification:

```text
same_object_route_constructible_next_pre_sampler
```

Evidence: D351 improves both strict pre-crisis endpoints but remains
pre-sampler. The best remaining gains are about `0.1999` for 2008Q2 and
`0.2555` for 2008Q3; this is not covariance, posterior, or output evidence.
D430 finds no public source same-object Appendix J artifact.

### Appendix K

Published objects: Tables K.6--K.7 and Figures K.13--K.15.

Required same-object route: the 1983Q1--2019Q4 extended-sample benchmark
model, the same-variant posterior object, and extended-sample table,
counterfactual, and prior/posterior IRF output.

D430 classification:

```text
true_blocker_candidate_geometry_nonidentification
```

Evidence: D368 shows Appendix K full-54 sampler mechanics are finite and
moving but weak and incoherent: the pass fraction for the split-chain proxy at
`R-hat <= 1.35` is about `0.148`, with worst proxy about `4.719`. D377 then
integrates D375--D376 and finds no missing source-contract repair candidate;
the best source-guarded transformed-coordinate move improves only about
`0.070` log posterior units, below the `0.5` promotion threshold. D430 finds
no public source same-object Appendix K artifact.

### Appendix L

Published objects: Table L.8 and Figures L.16--L.17.

Required same-object route: the borrower-household/private-loan model with
`\chi` and private-loan premium, the borrower-model posterior object, and
same-variant Table L.8 and borrower-model no-QE counterfactual outputs.

D430 classification:

```text
true_blocker_candidate_public_source_contract_omissions
```

Evidence: D392 narrows the Appendix L blocker by finding that `BAASpread`
exists in the data but is not wired as the Appendix L observable in the
captured YAML/scripts. D415 shows monotone boundary geometry remains after
bounded local repair; D419 tests private-loan scale and debt-stabilizer
sensitivities and finds `0` repair candidates. D419 names four public-source
omissions: private-loan stock or balance-sheet scale, patient/borrower
aggregation for consumption and labor observables, debt-stabilizer
calibration, and BAA/private-loan measurement/covariance route. D430 finds no
public source same-object Appendix L artifact.

## Report Implication

The committee report may say that Appendix I--L have been seriously audited
and that package-local diagnostics are extensive. It must not say that
Appendix I--L have been same-object replicated. The correct committee
language is:

```text
Appendix I--L same-object replication remains blocked under public/package-local
evidence. Appendix I and J are constructible pre-posterior routes. Appendix K
is a runnable but geometry/nonidentification-blocked route. Appendix L is a
finite approximation with public-source contract omissions.
```

## Nonclaims

D430 does not prove that private author materials do not exist. It does not
prove the published appendix is wrong. It does not certify posterior
convergence, final full-BGS recovery, exact lower-bound structural validation,
or final committee submission completion.

