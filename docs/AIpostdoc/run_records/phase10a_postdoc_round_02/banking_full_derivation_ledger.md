# Banking Full Derivation Ledger

Date: 2026-05-16T22:11:09+05:00
Dossier: `banking_c71_c75_c76_c77`
Status: `blocked_pending_derivation_with_admitted_local_subclaims`

## Standard Primitive Template

Gertler and Karadi (2011), Journal of Monetary Economics 58(1):17-34, is the relevant template
family for intermediary net worth, leverage/incentive constraints, survival, and unconventional
policy balance-sheet channels. It is a literature template, not ground truth for BGS.

## Local Subclaims Already Admitted

1. C.75: If the banker SDF includes the household deposit-return identity
   `X_t R^d_t = 1`, log-linearization gives `hat X_t = -r^d_t`. This supports the YAML-minus
   sign branch.
2. C.76 leading factor: rendered page review supports `theta/gamma` for the tested leading-factor
   sub-block; the prior `gamma*theta` reading is a text-extraction artifact for that sub-block.
3. C.77: bank-held and aggregate-asset new-banker entry laws are not generically equivalent under
   market clearing when household holdings and QE/central-bank holdings can vary.

## Derivation Obligations

| Object | Primitive derivation target | Current evidence | Required next test |
| --- | --- | --- | --- |
| C.71 incentive constraint | banker continuation value versus divertible assets | page/OCR uncertainty and branch reports | page-image review, then derive incentive condition and leverage relation |
| C.75 SDF | household SDF times banker continuation terms | admitted sign proposition | audit timing of `rd(-1)` against paper/YAML conventions |
| C.76 old-banker law | survival-weighted old-bank net worth with returns and growth normalization | leading-factor subclaim admitted | term-by-term derivation with lagged assets/returns |
| C.77 new-banker entry | startup transfer tied to prior intermediated assets | non-equivalence proposition admitted | rank alias, shortcut, source-generation artifact, and code-bug worlds |

## Branch Ranking After Current Evidence

- Dominant primitive candidate: paper bank-held C.77 plus YAML-minus C.75 plus page-reviewed C.76
  leading factor.
- Surviving implementation candidate: YAML aggregate C.77 as possible shortcut/alias/source
  artifact.
- Rejected generic equivalence: paper bank-held C.77 and YAML aggregate C.77 are not equivalent
  without extra restrictions.

## Why The Parent Dossier Remains Blocked

The core C.71 and full C.76 primitives are still missing. A thesis chapter may use admitted local
subclaims, but it must present the full banking block as a blocked dossier until those derivations
are completed.
