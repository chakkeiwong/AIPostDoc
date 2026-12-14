# BANK-SG300-030: C.75 Child Frontier Update

Date: 2026-05-19
Operation id: `OP-030`
Selected node: `CH-BANK-C75-SOURCE-GENERATION-PROOF-03`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `node_execution`

## Child Frontier

| Child node | Purpose | Stop condition |
| --- | --- | --- |
| `CH-BANK-C75-OMEGA-RATIO-TRACE-04` | trace whether C.75 uses the same `Lambda_t/Lambda_{t-1}` ratio as the identity | source line or derivation found, or precise missing-source certificate |
| `CH-BANK-C75-RD-SIGN-CONVENTION-04` | audit C.53, C.74, and C.75 `rd` sign consistency | sign reversal admitted or pruned |
| `CH-BANK-C75-TEX-WITNESS-04` | search only bounded local source/TeX artifacts already present in repo | witness found or local absence certificate |

## Controller Delta

C.75 should not receive adjacent work again until another family has been deepened or a Claude veto
requires patching.
