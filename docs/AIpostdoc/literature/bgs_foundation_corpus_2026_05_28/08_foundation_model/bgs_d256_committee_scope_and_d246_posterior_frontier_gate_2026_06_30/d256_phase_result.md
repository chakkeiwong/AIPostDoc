# D256 Committee Scope And D246 Posterior Frontier Gate

Date: 2026-06-30

Verdict: `D256_RESTRICTED_D246_SCOPE_NEXT_BLOCKER_IS_POSTERIOR_PREFLIGHT`

## Decision

The D245-D255 evidence makes a restricted D246/paper-shadow committee report
scientifically plausible as the next submission target. It does not make a
full final-BGS committee report ready.

The next executable blocker for the restricted D246 target is D246 posterior
evidence. D132/D136 cannot be reused as D246 posterior evidence because those
chains are for the older limited-B16 surface. D246 has same-surface
pydsge/Dynare runtime evidence and accepted-equivalent synthetic validation,
but it does not yet have its own bounded posterior mechanics, short-chain, or
long-chain diagnostic evidence.

## Scope Table

| target | status |
| --- | --- |
| restricted D246/paper-shadow report | plausible next report target, pending D246 posterior evidence and report integration |
| full final-BGS report | still blocked by final-candidate scope, posterior, exact OBC/approximation, effect-size validation, regeneration, and publication-grade synthetic validation |

## Blocker Table After D255

| blocker | restricted D246 status |
| --- | --- |
| final candidate / matched code surface | D246 promoted candidate; still needs explicit restricted-scope declaration |
| posterior evidence | open for D246 |
| exact OBC or accepted approximation | open |
| structural QE/CBL effect-size validation | open |
| independent regeneration | open |
| synthetic/known-truth validation | provisionally accepted-equivalent closed for D246 `0.15` synthetic code bridge |

## Next Frontier

Create and execute a D246 posterior preflight protocol. The first rung should
be bounded and evidence-oriented: import/setup, finite log posterior, proposal
or covariance availability, tiny/short mechanics smoke, and explicit stop
conditions before any long MCMC.

## Nonclaims

No final BGS, no D246 posterior evidence yet, no exact OBC, no QE/CBL
structural effect-size validation, no independent regeneration closure, no
paper-error accusation, and no committee-ready final report.
