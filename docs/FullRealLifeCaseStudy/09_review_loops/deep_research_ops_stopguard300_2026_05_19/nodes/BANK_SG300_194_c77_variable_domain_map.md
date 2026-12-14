# BANK-SG300-194: C.77 Variable Domain Map

Date: 2026-05-20
Operation id: `OP-194`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `source_witness_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

What variable-domain distinction controls the C.77 fork?

## Domain Map

| Variable | Domain | Witness |
| --- | --- | --- |
| `kb` | bank-held capital stock deviation | banking block and market clearing rows |
| `bb` | bank-held bond stock deviation | banking block and market clearing rows |
| `k` | aggregate capital stock deviation | `k = KH/K*kh + KB/K*kb + eps_qe_k` |
| `b` | aggregate bond stock deviation | `b = BH/B*bh + BB/B*bb + eps_qe_b` |
| `kh`, `bh` | household-held assets | market-clearing rows |
| `eps_qe_k`, `eps_qe_b` | QE wedges in aggregate clearing | market-clearing rows |

## Claim Delta

C.77 is a domain-selection fork: should new bankers inherit a share of bank-held assets or aggregate
economy-wide assets? The paper equation and current diagnostic branch choose bank-held assets; YAML
chooses aggregate assets.

## Forbidden Claim

Do not resolve this fork by renaming variables unless the household/QE residual is shown to vanish
or a runtime/source-generation witness explains the substitution.
