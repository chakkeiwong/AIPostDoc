# Chapter 15: bounded independent review of v45 to v47

Date: 2026-10-23. One read-only manuscript-review pass.

## Scope and verdict

Reviewed the complete `bgsrendercandidatebranches` arm of frozen
`recurrence_exec_v47/source/part_iv_candidate_and_evidence_route.tex` and
`sme_scene_branches.tex`, compared with frozen v45. Inspected the v45 reader
review, the v46 focused-check source and JSON, and the relevant frozen Chapter
14 derivations in `chapter_7_source_led_archive.tex`. The Chapter 17 arm was
checked for preservation only. No manuscript, model, or historical result was
edited.

**No blocking mathematical or pedagogical regression was found in the scoped
v45-to-v47 changes.** The additions repair the identified distinctions between
conditional means and realizations, dates, levels and deviations, unit
transformations, and local tests versus equilibrium responses. Two inherited
wording cautions remain below; neither is a new v47 regression.

Skeptical preflight: v45 is the named comparator, not an older integrated
edition; frozen v47 is the target, not the active source tree. The question is
whether these explanatory changes introduce a local mathematical/source or
teaching regression. A wrong sign, date, unit, derivative, source attribution
relative to the inspected derivations, or an unsupported equilibrium inference
would block. Algebra checks and preserved displays are supporting diagnostics,
not comprehension or source-truth criteria. One pass ends at this record; no
model execution, new calibration, broad source audit, or whole-book verdict is
authorized by it.

## Checked findings

- **Conditional Euler, lines 89–161:** the contracted return is explicitly
  predetermined. Linearization yields the conditional mean restriction, and
  the realized multiplier retains its mean-zero news. The product rule retains
  steady `M`; the sign example moves both rows to `t+1` before entering today's
  expected valuation. This agrees with Chapter 14's C.75 derivation. The new
  lines 46–51 correctly reject sequential equilibrium adjustment.
- **Entrant transfer, lines 178–284 and the teaching scene:** the 100/170/20
  example now uses the stationary C.25 level account. A sale at `t` changes the
  alternative transfers at `t+1` from 10 to 8; the total-base transfer stays
  17. The change is -2 versus zero. Today's entrants and the hybrid's reference
  wealth are kept separate. This matches Chapter 14's lag and detrending. A
  successful holder-swap test is no longer called proof of every C.77
  coefficient.
- **Shock scaling, lines 326–380:** subtraction explicitly fixes inherited
  capital and investment. The AR(1) illustration consistently rescales the
  disturbance, innovation, variance, initial condition, and every occurrence
  in the first-order condition; it also flags cross-shock covariance. The
  nonzero conversion requirement is stated. It agrees with Chapter 14's
  C.58–C.59 normalization and does not claim equal equilibrium paths from the
  coefficient comparison.
- **Bond returns, lines 443–462:** the 1.0096 realized return on yesterday's
  acquisition and the approximately 0.990099 next return on today's 1.01
  acquisition refer to different dated contracts. The fixed future numerator
  and the first-order versus exact reciprocal change are explicit. No forward
  spread sign is inferred from the current realized-return test alone.
- **Liquidity, lines 489–597:** the quotient derivative at zero liquidity and
  positive reference output is correct. Collection of the scalar fixed point
  is correct. Nonzero denominator, absolute continuation coefficient below
  one, and vanishing terminal contribution are distinguished. The source/YAML
  difference is preserved, and the scalar forward calculation is explicitly
  excluded from a full stochastic solution claim.
- **Capital payoff, lines 616–689:** the expanded product differential agrees
  with Chapter 14 under the stated source cost convention and reference
  normalization. The utilization FOC removes the direct utilization term, not
  utilization's effect through marginal product. Gross versus net output,
  the 90/100 example, and the lagged acquisition-price coefficient are correct.
  The inherited-services test fixes utilization, labor, and technology, and
  explicitly separates the general-equilibrium investment response.

## Inherited wording cautions

1. `sme_scene_branches.tex`, lines 27–28: different transition laws
   “therefore imply different persistence” is stronger than the displayed
   one-period transfer arithmetic establishes. The laws can change subsequent
   persistence; the amount or even a strict difference in equilibrium
   persistence requires the remaining system. Suggested wording: “can imply
   different persistence once combined with the remaining equations.”
2. Main file, lines 339–341: “The difference changes productive capital,
   rental rates, the capital payoff, Tobin's q, and the bank's capital shadow
   value” should be read as identifying possible downstream receivers, not
   proving every equilibrium response is nonzero. The new preceding caveat
   limits the calculation correctly. “Can propagate to” would make the
   inherited sentence equally precise.

These are modest tightening opportunities, not grounds to reject the new
derivations. This review does not infer a solved equilibrium response from
either sentence.

## Verification and limits

Adapted the existing v46 focused checks in memory to point at frozen v47,
disabled both artifact-writing lines, and executed them with local `python3`.
All 19 algebra/arithmetic and eight preservation checks passed (about 0.32
seconds); the original v46 script and JSON were not overwritten. The algebra
tests use explicitly supplied expressions, not automatic extraction of every
TeX formula, so the manual comparison above remains necessary. Independent
inventory inspection found all 24 Chapter 15 numbered display environments
and 24 labels identical to v45; the later Chapter 17 arm is byte-identical.

| Ledger | Bounded finding | Unresolved limit |
| --- | --- | --- |
| Reader comprehension | Dates, conditioning, units, and local restrictions are more explicit in the source. | No fresh rendered or human-reader acceptance in this pass. |
| Mathematical integrity | Named local derivations and examples checked; no new blocking defect found. | No full stochastic equilibrium, numerical model, or historical computation checked. |
| Source fidelity | Additions agree with inspected frozen Chapter 14 derivations; numbered mathematics is preserved. | Original papers, appendices, YAML, and source-version provenance were not independently re-audited. |
| Typography | No typography verdict. | V47 rendered pages, navigation, and page breaks were not inspected here. |

Frozen source SHA256 values:

- v45 main: `3dc7b3c853bca135792db6c91ca2344d90ab885e11cee8cb891c35af11386a48`
- v47 main: `40d5d25cefad9b4d70740ddfd170b825c1c884e825816c50c23e221eb4834dc0`
- v45 scene: `39f2d3cbc87bf406ecdfd247af226694c5fa3dce4066b06530cbf6070ba85e08`
- v47 scene: `f295581d8377f3f4b7b6128dd4f8fa339d499adce8a37749149fe85605d0d23a`

Repository HEAD was `f26063c22d56eeb128bb7552ab9dfa402d75b22a`; the release
tree is untracked, so the frozen-file hashes bind this review. The scholarly
readability validator returned structural consistency only. This is focused
independent review evidence, not whole-book correctness, human acceptance,
release approval, or a new readability milestone.
