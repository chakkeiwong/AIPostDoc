# DATA-SG300-149: Data/OBC Candidate Status V4

Selected node: `DATA-HELPER-EXPANSION-RESOLVER-SUBPLAN-03`
Primary node: `DATA-OBC-SG300`
Operation type: `candidate_model_documentation_operation`
Target chapter: Data, measurement, and OBC/runtime
Review target: `documented_candidate_model`

## Candidate Component

Candidate id: `DCM-DATA-OBC-HELPER-CONTRACT-V2`

Scope:

- diagnostic observation contract;
- helper expansion rows for growth and spread observables;
- lead-dependency policy for `GZSpread`;
- OBC/runtime badge contract.

## Candidate Conditions

| Condition | Status |
| --- | --- |
| equation inventory | YAML observables, helper equations, constraint block |
| assumptions | diagnostic measurement contract only; no solved-state observation matrix |
| no known contradiction | none inside diagnostic contract |
| source/witness map | YAML lines 116-157 and 139-145 |
| competing worlds | diagnostic helper contract vs production observation matrix |
| rejected worlds | YAML observable list alone is likelihood readiness |
| `.mod` disposition | data/OBC badge input only; no promotion |
| next tests | implemented helper resolver, solved-state manifest, runtime OBC inspector |

## Status

`documented_candidate_model_pending_claude_review`.

This is not likelihood readiness, TFP readiness, or implementation-ready OBC support.
