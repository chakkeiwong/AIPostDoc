# BGS D385 Existing-Chain Ridge Posterior Diagnostic Plan

Date: 2026-07-03 HKT

## Objective

Continue the active BGS committee-submission goal after D384. D384 defined a
ridge-aware posterior protocol but did not run posterior diagnostics. D385 uses
the existing D282 short posterior-mechanics chains and projects them onto the
D384 theta/sig_i/sig_r ridge to decide whether the existing posterior evidence
can support a restricted posterior statement, or whether the D383
nonidentification boundary remains live.

D385 is a continuation block. It must not be treated as overall BGS completion.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Do the existing D282 active-lambda chains, when audited along the D384 ridge coordinate, support a restricted posterior diagnostic statement, or do they remain diagnostic-only because ridge movement/mixing is unresolved? |
| baseline/comparator | D282 two-replicate short posterior diagnostic; D383 nonidentification certificate; D384 ridge protocol and ridge basis. |
| primary criterion | Existing-chain posterior evidence may be used only if the ridge coordinate is finite, both D282 seeds have nondegenerate movement, seed-level medians are close relative to pooled ridge dispersion, rough split diagnostics are not alarming, high-probability draws are not concentrated at profile/support boundaries, and the result states diagnostic-only nonclaims. |
| veto diagnostics | Missing D282 chains; missing D384 basis; zero/near-zero ridge movement; seed median separation > 1 pooled SD; rough split R-hat > 1.2 for ridge coordinate; high-probability ridge draws concentrated at declared profile boundaries; any claim of publication-grade convergence or final BGS truth. |
| explanatory diagnostics | Ridge-coordinate quantiles by seed, orthogonal norm quantiles, theta/sig_i/sig_r fractional displacement, correlation of ridge coordinate with log posterior, high-log-probability location, existing D282 acceptance and lambda boundary status. |
| what will not be concluded | No publication-grade posterior convergence, no final full-BGS surface authority, no exact OBC/effect-size validation, no paper-error claim, no Appendix I--L replication closure. |
| preserving artifact | D385 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d385_existing_chain_ridge_posterior_diagnostic_2026_07_03/`. |

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D384 ridge basis `(0.4041, -0.5317, -0.7443)` | D384 protocol from D299/D301/D302 profile evidence | This is the exact coordinate the previous phase declared necessary for posterior checks. | If the basis is wrong, D385 audits the wrong direction. | Require D384 basis file and report its source. | reviewed default for D385 |
| fractional displacement from D279 active-lambda mode | D302 profile grid and D384 basis were expressed as parameter fractions | Keeps chain projection on the same scale as the source profile evidence. | Absolute-value projection would overweight high-scale parameters. | Report the anchor values and fractional quantiles. | reviewed default for D385 |
| rough split diagnostics only | D282 chains are short ensemble chains | Avoids pretending D282 is publication-grade MCMC. | R-hat/ESS-like numbers can be falsely reassuring. | Label as rough, require nonclaims, and preserve D383 boundary unless all ridge checks are benign. | diagnostic-only |
| boundary proxy from D302 profile grid limits | D302/D384 profile evidence uses bounded theta/sigma fraction grids | Detects whether high-log-probability samples sit at the explored ridge edge. | Grid-edge proxy is not a true posterior support boundary. | Report it as profile-boundary evidence only. | explanatory/veto if extreme |

## Skeptical Plan Audit

| risk | response |
| --- | --- |
| Wrong baseline | PASS: D385 uses the existing D282 chains and D384 coordinate; it does not switch surface or model. |
| Proxy promoted to final convergence | PASS: rough diagnostics can only support a restricted diagnostic statement and cannot certify publication-grade posterior convergence. |
| Missing stop condition | PASS: stop with a phase result after existing-chain audit; no new sampler is launched in D385. |
| Commands would not answer question | PASS: projection of D282 chains onto D384 ridge directly answers whether D282 evidence satisfies the new protocol. |
| False completion repeat | PASS: D385 closure labels must say phase diagnostic only, and remaining OBC/effect-size, Appendix I--L, and final-surface blockers remain open. |

Verdict:

```text
D385_PLAN_AUDIT_PASS_EXISTING_CHAIN_RIDGE_DIAGNOSTIC
```

## Work Order

1. Create the D385 package and script.
2. Load D282 chain HDF5 files, D282 result JSON, and D384 ridge basis.
3. Compute theta/sig_i/sig_r fractional displacement from the D279 active-lambda mode.
4. Project every draw onto the D384 ridge coordinate and orthogonal residual norm.
5. Summarize ridge movement, rough split diagnostics, high-log-probability location, and profile-boundary rates.
6. Write phase result, node card, senior-PI readout, and gap-ledger update.
7. Do not mark the overall BGS goal complete.

## Closure Labels

Allowed:

```text
D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_SUPPORT_WITH_LIMITS
D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_BLOCKED_BY_RIDGE_MIXING
D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_BLOCKED_BY_BOUNDARY
D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_INPUTS_MISSING
```

Forbidden:

```text
POSTERIOR_CONVERGENCE_CLAIM
OVERALL_BGS_GOAL_COMPLETE
FINAL_FULL_BGS_SURFACE_AUTHORITY
```
