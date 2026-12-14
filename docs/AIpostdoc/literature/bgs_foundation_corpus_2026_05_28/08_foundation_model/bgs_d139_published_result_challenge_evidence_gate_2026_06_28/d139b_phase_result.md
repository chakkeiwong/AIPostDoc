# D139B Phase Result: Published-Result Challenge Evidence Gate

Date: 2026-06-28

## Verdict

```text
D139_PUBLISHED_CLAIM_UNVERIFIED_CURRENT_EVIDENCE_INSUFFICIENT_FOR_ACCUSATION
```

D139B closes Goal 2 conservatively. We do not currently have a defensible
published-result challenge. D139A passed Goal 1 for the B16 raw/mode
pydsge-Dynare likelihood bridge, but the published BGS headline claims require
evidence outside that certified surface.

## Why The Verdict Is Conservative

D139A is important: it shows that our package-local B16 raw/mode pydsge surface
and a package-local Dynare replay are likelihood-consistent, with likelihood
residual `0.05348621221992289`. This reduces the chance that the B16 raw/mode
candidate is merely a local implementation artifact.

But the published claims are not raw/mode likelihood claims. The central claims
are about QE counterfactuals, inflation, investment, consumption, posterior
estimation with the ZLB, and robustness/extensions. Those require shock
extraction, counterfactual runtime, posterior economic interpretation,
active-CBL/full Section 5 truth where relevant, and stronger surface bridges.
The current accepted endpoint explicitly does not claim those things.

## Evidence Used

| evidence | role |
| --- | --- |
| D139A same-surface bridge | Goal 1 implementation-consistency evidence for B16 raw/mode surface |
| D138 final code/doc gate | strong-tau-with-limits B16 endpoint, not full BGS truth |
| D137 report | current reader-facing B16 report candidate with explicit nonclaims |
| D136 strong tau continuation | posterior-diagnostic support with limits, not publication-grade posterior convergence |
| D118 active `lamb_cbl` decision | active CBL remains separate model-design frontier |
| BGS primary paper reading note | source anchors for target claims and model blocks |
| canonical source/code registries | source/code witness boundaries |

## Claim-Class Decision

| claim class | D139B decision |
| --- | --- |
| `paper_result_replicated` | no |
| `local_reconstruction_blocked` | yes for full author replication and stronger claim surfaces |
| `published_claim_unverified` | yes, main verdict |
| `published_claim_likely_wrong_with_evidence` | no |
| `published_claim_wrong_high_confidence` | no |

## Minimal Contradiction Test

No minimal contradiction package exists. In particular, there is no current
artifact showing that an exact published BGS claim cannot be reproduced under
the paper's own stated or author-code assumptions after ruling out local
implementation, data, prior, sampler, measurement, normalization, and
environment explanations.

## Remaining Work Before Any Paper Challenge

1. Choose one exact published target, such as the annual inflation effect,
   investment counterfactual, consumption crowd-out, endogenous-QE robustness,
   or full author posterior replication.
2. Build the corresponding same-surface replication bridge if D139A did not
   certify that surface.
3. Reproduce the target under a source-faithful author/paper setup or document
   the exact blocker.
4. Only if a contradiction survives all local-bug and claim-class explanations,
   open a published-result challenge dossier.

## Nonclaims

```text
No claim that the published BGS paper is wrong.
No author-error accusation.
No published headline replication.
No published headline refutation.
No active lamb_cbl repair.
No full-54 or full Section 5 truth.
No posterior moment or economic interpretation.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
```
