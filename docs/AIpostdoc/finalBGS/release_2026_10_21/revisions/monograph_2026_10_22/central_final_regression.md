# Focused central-chapter rendered regression: frozen monograph v4

## Binding and scope

- PDF: `../../build_evidence/monograph_v4/bgs_release_candidate_2026_10_21.pdf`.
- SHA256, independently recomputed: `d0decce009e5d096bbeee1890881377bcf162d521519d928e041b4ebca7d9063`.
- Length: 529 physical pages. Printed body page = physical page minus 15.
- Comparator: frozen v3, SHA256 `00fa715162e0d01df8dd3ddd2348123d652505dc13ff9b783d7109d14c8b7773`, reviewed continuously at physical pages 191–340 in `central_revised_review.md`.
- Task: check the author's subsequent repairs in Chapters 12–18, especially moved convention cases, local reference assumptions, QE aggregate units, the partial installation channel, relocated-method transitions, and retrospective chapter references.
- No manuscript edits or economic model execution. This is a focused regression, not a fresh whole-book read or human-reader acceptance.

## Skeptical preflight

The review uses actual v4 text and table-of-contents locations to navigate, followed by individual rendered page images. Page-map similarity is only a locator; it cannot establish visual or mathematical preservation. A repair passes only when its new wording or equation resolves the named issue in the surrounding reader path without changing the declared source/code boundary. Reflow and page count are not evidence of improved comprehension. The review stops after the named repairs and adjacent boundaries have been checked; a concrete new defect triggers a focused report to the author.

The initial navigation locates Chapter 12 at physical page 194, Chapter 13 at 221, Chapter 14 at 228, Chapter 15 at 292, Chapter 16 at 303, Chapter 17 at 316, and Chapter 18 at 325. These are v4 locations, not inherited v3 page assumptions.

## Actual rendered reading

Inspected 54 v4 physical pages individually at 110 dpi, in batches of six. Images and binding metadata are in `central_final_rendered/`. The exact inspected set is:

```text
193–199, 212–228, 246, 250, 255–257, 267–268,
278–286, 290–292, 311–315, 321–322, 325–326, 339–340.
```

No other v4 pages are claimed as rendered-read by this regression. The earlier complete central-chapter read remains bound to v3, not relabeled as v4.

| V4 physical pages | Actual reading and result |
|---|---|
| 193–199 | Read the Part IV entry, Chapter 12 opening, rate and spell definitions, complete scalar-to-matrix filtering bridge, and payoff transition. Chapter 12 now reaches actual versus notional rates on its first page. The repeated initial toy-world tour is removed from this entry. Covariance sizes, centered columns, `J−1` cancellation, rank, regularization, and approximation limits remain readable after reflow. |
| 212–215 | Read the end of the auxiliary bank example, liquidity units, policy/clearing receivers, first-order coordinate transformation, and shocks. These precede the convention cases, so those cases now have the mechanisms they test. Auxiliary-versus-literal-BGS boundaries remain explicit. |
| 216–218 | Read all six moved convention cases and their closing interpretation. Capital timing and limiting cases, finite-value/homogeneity qualifications for the continuation derivative, source/hybrid/total entrant distinctions, both investment-shock receivers, the nominal-coupon toy bond, and zero-stock conversion all survive. The investment-shock example now explicitly connects the multiplicative efficiency primitive to both BGS receiving equations. |
| 219–228 | Read Chapter 12's source-reference list and ending, all of Chapter 13, and the Chapter 14 entry. The installation argument on page 224 is explicitly one route and names demand, labor, utilization, and expectations as earlier channels. It also states that this sequence does not determine the full inflation sign. Chapter 13's closing now points to the next chapter rather than introducing Part IV again. The Chapter 14 opening accurately places method/filter application after the economic equations. A minor earlier Part IV phrase remains on page 220, recorded below. |
| 246, 250 | Read the full pages containing the early capacity and resource expansions. Page 246 states `Q=1` before using `A^K=K_b` and retains the bond price. Page 250 states `a(U)=0` at the reference, explains why the inherited-capital perturbation vanishes, and retains the growth scaling. Both local assumption-placement findings are resolved. |
| 255–257 | Read both investment receivers, the producer derivative, utilization cancellation, C62 collection, resource derivative, and the Phillips transition. The substantive qualifications survive. The adjacent physical-MPK equality still repeats on page 256; this is a residual pacing issue, not a lost mathematical step. |
| 267–268 | Read the fiscal expansion, complete bond-return derivative, literal faulty row, hypothetical coefficient renaming, actual/notional rate, and liquidity/clearing continuation. Signs, price cancellation, code boundary, and differing tax/decay coefficients survive. The source-error verdict remains repeated across the page boundary. |
| 278–280 | Read QE aggregation, steady helpers, distinct liquidity fixed points, endogenous QE, and the method transition. Page 278 gives both `Btilde+Ktilde+cbl/4` for annualized GDP and `4 Btilde+4 Ktilde+cbl` for quarterly GDP when `cbl` uses the quarterly convention. It states that the unweighted legacy sum requires common units and does not infer historical implementation correctness from names. Source AR1 versus historical AR2 non-nesting and the zero-persistence liquidity discriminator survive. |
| 281–286 | Read the full moved method/filter/spell sequence. The old claims that these passages precede BGS empirical equations or equation families are gone. The prose now refers to the already-derived observation equations and returns from inference to the three rate roles. Prior ensemble, source measurement-noise placement, conditional-versus-realized distinctions, rank limits, historical AR2 versus source AR1, and regime inequalities remain intact. |
| 290–292 | Read the closing diagnostics, Applied Bridge, and Chapter 15 entry. Local residual checks are still not sufficient model-validation conditions. Chapter 14 closes the assembled economy before Chapter 15 asks which supported source/code distinctions remain. No reflow damage was found. |
| 311–315 | Read the end of Chapter 16 and all its end reference material. The adjacent duplicate absence-of-corrected-run statement is removed. The historical-computation transition is clear. Source, notation, units, timing, and added-model-component tables remain legible and occur after the joint calculations. The short final page is harmless. |
| 321–322 | Read the historical-evidence ending and retrospective paragraph. The former vague supplementary-chapters sentence now explicitly locates coefficient propagation in Chapter 16, corrections in the following issues chapters, and numerical detail in the later technical record. Historical calculations still retain their executed equation identities. |
| 325–326, 339–340 | Read Chapter 18's opening and ending as boundary checks. The installation-channel qualification agrees with the Chapter 13 repair. The first-page correction table is legible, conditional reconstruction errors remain distinguished from observed source/code discrepancies, and the ending leads coherently to computational repairs. |

## Disposition

All substantive named repairs pass this focused rendered regression. The relocated examples retain their distinct mathematical purposes, the local reference assumptions are stated before they are used, the QE aggregate is dimensionally explicit, and the method and retrospective chapter transitions reflect their current positions. No new substantive mathematical or rendering defect was found in the inspected pages. This finding is confined to the named repairs and the inspected surrounding passages.

Three non-blocking editorial limitations remain in frozen v4:

1. Physical page 220 says, "The next chapter follows one seller transaction through that chain. Part IV then states ..." although Chapter 12 is already inside Part IV. "The following chapters then state ..." would resolve the stale forward location. Sent to the author during this regression.
2. The moved generic nominal-coupon bond example on page 217 still lacks an immediate sentence distinguishing its teaching convention from BGS's real-coupon/decay payoff. The equation declares its own coupon assumption and is not wrong under that assumption; this is a reader-bridge limitation already identified in the v3 review.
3. Minor mathematical repetition remains at page 256, equations 14.156–14.157, and in the C79 verdict across pages 267–268. These duplicates were not removed in frozen v4. They do not alter the preserved derivations or invalidate the substantive repairs.

Repeated diagrams, question headings, and broader naturalness concerns remain outside the claim of this regression. Human reading pleasure and final acceptance require human judgment. This report does not certify the complete model, historical code, full v4 book, or any unexecuted corrected system.

## Completion

Focused regression complete on the stated v4 hash. The only files created or edited by this reviewer were this report and its rendering evidence. Manuscript source was not changed. Later author edits, if any, require their own binding and are not credited to frozen v4.
