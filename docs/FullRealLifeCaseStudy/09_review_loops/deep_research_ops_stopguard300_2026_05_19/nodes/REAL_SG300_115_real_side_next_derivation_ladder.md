# REAL-SG300-115: Real-Side Next Derivation Ladder

Date: 2026-05-20
Operation id: `OP-115`
Selected node: `REAL-CAPITAL-PRODUCER-SHOCK-NORMALIZATION-04`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `node_execution`

## Next Ladder

1. Derive `v_i` contribution in the C.11 FOC.
2. Derive `v_i` contribution in the capital accumulation law.
3. Match both contributions to YAML `eps_i`.
4. Reconcile the q-loading and shock-loading coefficients under the same normalization.
5. Only then consider a chapter-package promotion for the full investment block.

## Claim Delta

The real-side frontier is now a sequenced derivation ladder rather than a broad "FOC incomplete"
blocker.
