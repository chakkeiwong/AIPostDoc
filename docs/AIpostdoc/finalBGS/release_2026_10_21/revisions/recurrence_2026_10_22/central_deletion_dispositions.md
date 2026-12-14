# Central chapters: deletion dispositions

Date: 2026-10-22. Scope: active Chapters 14–18 only. Status: complete for the
bounded passage-level audit described below.

## Evidence contract and skeptical preflight

This is a read-only manuscript audit of the passage changes from frozen
`integrated_v16` through `monograph_v7` to `recurrence_exec_v6`. The question is
whether removed explanation, derivation, qualification, or source comparison
has an adequate active destination, or instead needs restoration or recasting.
The deliverable is this disposition note; no manuscript repair is authorized
for this reviewer.

The comparator is the actual frozen v16 source/PDF, not the consolidation plan.
The plan supplies preservation obligations but cannot demonstrate preservation.
Equation-label survival, page counts, compilation, and archived inactive source
are not sufficient evidence. Each material disposition must identify the old
passage, the change, and the current prose or a precise unresolved destination.
Selected rendered pages check local presentation; they do not establish a
continuous complete-chapter or whole-book read.

Preflight: the frozen wrappers activate `bgscontinuousflag` and route Chapter 14
through `chapter_7_source_led_archive.tex`, Chapter 15 through the branch portion
of `part_iv_candidate_and_evidence_route.tex`, Chapter 16 through the specification
portion of `part_iv_candidate_and_evidence_archive.tex`, Chapter 17 through the
experiment portion of the route file, and Chapter 18 through
`paper_appendix_mathematical_issues_reader_chapter.tex`. The detailed-evidence
portion of the archive is not part of active Chapter 16. This avoids using an
inactive archive as a preservation destination. The task does not compare
numerical methods or promote scientific conclusions; it checks editorial
preservation. It stops at a bounded passage-level disposition, not human
acceptance. The preflight passes on that scope.

## Frozen bindings

All build directories below are under `build_evidence/` in this release.
Actual PDF hashes were independently checked against their manifests.

| Build | PDF pages | PDF SHA256 |
|---|---:|---|
| integrated_v16 | 554 | `b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0` |
| monograph_v7 | 529 | `75986b7f9a149f68f8e670cabea61106e655e25502f77251055a4149d68a2578` |
| recurrence_exec_v6 | 531 | `62b2f837d2f408b1e90f982c8d2275a8bca63b093ed2bc969b3cb19443c775c3` |

Source line references in this note are local to the named frozen build.
The current chapter starts are printed pp.213, 278, 289, 302, and 311
respectively; v16 starts were pp.213, 293, 304, 324, and 333.

## Disposition ledger

Line references below are local to the frozen source directory named in the
first table. `S` denotes `chapter_7_source_led_archive.tex`; `A` denotes
`part_iv_candidate_and_evidence_archive.tex`; `T` denotes
`part_iv_candidate_and_evidence_route.tex`; `P` denotes
`paper_appendix_mathematical_issues_reader_chapter.tex`. “Current” refers to
the active `recurrence_exec_v6` source unless another build is named. The
disposition concerns the passage removed or recomposed, rather than whether
each scientific derivation has independently been re-proved.

### Chapter 14: source derivations

| Removed or recomposed v16 passage | Active destination and preservation check | Disposition |
|---|---|---|
| S8–54, introductory source-row and reading guides | The shorter v6 opening at S5–16 gives the chapter's level-to-approximation-to-shocks sequence and maintains the source / derivative / historical-code distinction. Local reading instructions and repeated guide questions are unnecessary beside the worked row ladders. | **keep-omitted** for the repetitive guide; **retain-current** for the governing distinctions. |
| S55–743, applied method, filter, spell consistency, worked transmission, and candidate diagnostics, moved from the beginning of the old chapter | The active v6 destination is S3838–4526. Block comparison found the technical passage substantially identical, with three transition sentences and whitespace changed. The destination follows the BGS derivations and is still active; it is not being inferred from the old section's label. | **retain-current** (relocation). |
| S745–2233, composition and source-level household/firm/bank/policy/fiscal sequence | A direct block comparison with v6 S18–1508 finds only the changed composition transition, removal of one roadmap box, replacement of “safe portion” by “net incentive cost,” and explicit additions of the capital-price normalization and zero steady utilization-cost assumption. All underlying source-level derivations in this range remain active. | **retain-current** for the source sequence and clarifications; **keep-omitted** for the roadmap box. |
| S2322–2676, preview of the nonfinancial linear block | The source-inheritance and dependency map are at v6 S1597–1632; the derived C.52–C.68 rows and source/YAML distinctions continue through S2098. The current account explicitly distinguishes direct holdings from investment and says the dependency arrows do not solve the equilibrium sequentially. The Euler/habit detrending and \(h\gamma\) versus \(h/\gamma\) issue are at S1634–1746; Fisher and code-wedge scaling at S1748–1806; holdings and steady spreads at S1809–1860; wage markup at S1862–1880; investment-shock units at S1882–1927; capital services, return timing, and gross/net output at S1929–1967; C.62 payoff and source/YAML boundary at S1968–2004; C.66 and the resource-cost interpretation at S2019–2048; Phillips denominators and signs at S2050–2092. The source C.62 transfer retains the bracket differentiation, utilization cancellation, acquisition timing, and explicit unresolved mapping / unevaluated-correction boundary. | **retain-current** for the derivations and qualifications; **keep-omitted** for the former preview repetition. Selected rendered v6 pp.238 and 243 are legible and show the Euler and payoff passages in their current setting. |
| S3026–3511, financial-block preview and source comparisons | The active C.69–C.77 ladder is v6 S2099–2624. It retains the fixed-shadow/equilibrium distinction; product-rule derivation of C.71; literal printed versus corrected C.71; zero-baseline liquidity units; conditional Euler, current/lagged funding dates, and C.72–C.75 comparisons; the deposit substitution and net-worth product rule in C.76; and the C.77 distinction among source bank-held, pure total-asset comparator, and historical YAML hybrid. The active prose calls the capital product its “net incentive cost” (S2320), appropriately replacing the old “safe portion” phrase; it also distinguishes the entrant transfer from survivors and equilibrium capacity. The old local perturbation subsection S3902–4044 is present unchanged as v6 S2627–2769. | **retain-current** for the derivations; **keep-omitted** for the repeated preview. Do not restore “safe portion” or the loose “previous new-bank net worth” wording. The derivative of \(\mu/(1+\mu)\) is explained in the active C.69 derivation rather than repeated as a stand-alone display. Selected rendered v6 pp.247–248 are legible for C.71–C.76. |
| S4045–4181, fiscal, bond, floor, purchase, and measurement preview | The active C.78–C.85 discussion is v6 S2770–2954. It retains fiscal level contributions, debt timing, the bond-return derivative and printed error, the distinction between bond decay and tax feedback, the policy-floor relation, liquidity units, asset clearing, and the separation between structural purchase residuals and observed GDP-scaled shares. The current chapter adds a dated bond example at S2826–2837. | **retain-current**; the deleted summary equations do not need a second copy. |
| S4318–4400, “what this ladder proves” and the C.86–C.96 state-role table | The compact table is absent, but each active shock process is paired with its receiver in v6 S2999–3431: C.86 household/bank funding; C.87–C.88 production, marginal cost, resource and fiscal rows; C.89 notional policy; C.90 investment and capital; C.91–C.92 Phillips curves; C.93 incentive constraint and bank values; C.94–C.95 clearing and measurement; C.96 level liquidity and its observation bridge. General timing and the one-state AR(1) variance now precede the rows at S2956–2997. | **retain-current** for the state/receiver map; **keep-omitted** for the repeated table and recap. |
| S4571–4792, process-mechanics discussion and covariance preview | The process mechanics are consolidated at v6 S2956–3432. Specific retained distinctions include the technology-state versus historical YAML innovation loading (S3022–3066); investment shock scaling (S3089–3108); ARMA negative echo and stored innovation (S3110–3161); divertibility state versus endogenous multiplier and factor-of-ten conversion (S3164–3215); AR(2) policy states and purchase residuals versus observables (S3218–3333); and liquidity's zero-level bridge (S3336–3359). Ordered covariance and nonminimal state qualifications appear at S3361–3431. The old mechanics are consolidated, not simply dropped. | **retain-current**; repeated general process descriptions are **keep-omitted**. |
| S4793–4966, AR(2) memory, purchase/clearing distinction, liquidity units, covariance ordering, and state-count/closure boundary | The companion matrix and polynomial-root qualification survive at v6 S3262–3297, purchase/clearing distinctions at S3299–3333, liquidity and identification distinction at S3336–3359, covariance/state-memory qualifications at S3361–3431, and the incomplete-executable-system boundary at S3433–3459. The fifteen-coordinate vector remains a generic construction with degeneration/cancellation qualifications. | **retain-current**. Repeated C.96 process displays can remain omitted because the process is active in C.81 and explicitly referenced at C.96. |
| S4967–5220, post-C.96 full-system preview and closure claims | The active completion discussion is v6 S3433–3778. It retains the flex-allocation boundary (S3461–3530), spread and leverage helpers including net worth (S3532–3596), growth and rate observation mappings (S3598–3661), common-unit aggregation of capital/bond purchases and liquidity (S3663–3704), steady-state constants (S3706–3744), and distinct source/YAML liquidity fixed points, convergence qualifications, and unevaluated repair (S3746–3768). Closure limits are stated at S3433–3459 and S3770–3778. | **retain-current**; redundant preview and recap are **keep-omitted**. |
| S5503–5555, endogenous-QE extension | The extension remains active at v6 S3780–3832. | **retain-current** (substantively unchanged). |
| S2234–2310, direct-holding level equations and explanation | The passage remains active at v6 S1509–1585. | **retain-current** (substantively unchanged). |

The selected v6 renderings of pp.238, 243, 247, and 248 were inspected at page scale. They show the dependency map and Euler derivation, capital-return and resource-cost explanation, C.71 sign/unit discussion, and C.75 timing/news distinctions without evident clipping. These are local presentation checks, not a continuous visual read of Chapter 14.

### Chapter 15: specification choices

The v16→v7 changes in the active branch portion of `T` are additions or
rephrasings rather than loss of a material derivation. At T508 onward, the
utilization first-order condition now shows the cancellation in
\(\mathrm d[UJ-\Psi(U)]\) and explains that utilization can still affect the
equilibrium marginal product. Current T548–573 retains the explicit rejection
of an eight-member cross-product and the conditions for interpreting a future
comparison. The
candidate distinction among source errors, code departures, and deliberate
comparators remains in the active chapter and is developed in the current
Chapter 16 equations. No Chapter 15 passage was found that merits restoration.

**Disposition: retain-current.** This is a source-diff check, not a separate
continuous rendered read of Chapter 15.

### Chapter 16: joint consequences

| Removed or recomposed v16 passage | Active destination and preservation check | Disposition |
|---|---|---|
| A1–222, repeated motivation, construction instructions, candidate tree, and issue list | Current A1–23 states the source-error / code-departure / comparator distinction and sets up the dated consequence calculations. The actual calculations follow in A24–702. The source discrepancy versus an intentionally changed transfer law remains explicit. | **keep-omitted** for the duplicated workflow and tree; **retain-current** for the distinctions and scope. |
| A367–421, balance-sheet/capacity and monetary-policy deltas | Current A314–350 preserves the liquidity balance sheet, incentive constraint, capacity coefficients and interiority condition; A625–647 preserves the notional/actual rate distinction and local spread-response implication. | **retain-current** (recomposed into the relevant consequence sections). |
| A424–574 and A1021–1053, preview maps and summary table | These are not reproduced as another table. Their substantive branches and receiving equations are worked locally: SDF A24–135, bond A137–207, liquidity A209–312, entrant capitalization A352–479, investment A481–585, and source/YAML closure A649–688. | **keep-omitted** for duplicate preview/table; **retain-current** for the derivations. |
| A575–607, A737–761, A1055–1077, SDF and bank-shadow propagation in separated blocks | Current A24–135 combines the dated deposit Euler conditions, correct/literal C.75 rows, conditional-mean news qualification, explicit funding-term cancellation, and effects on capital, bond, and net-worth shadows. | **retain-current**. The selected rendered v6 p.290 shows these relations together and legibly. |
| A676–688, A804–838, A869–904, A906–941, A943–991, bond and liquidity consistency tests | Current A137–312 derives the bond payoff from levels, separates current service from forward return, propagates the branch into bank value, observed spread and fiscal accounting, and keeps level liquidity distinct from the GDP-share measurement. The historical liquidity helper and its partial derivatives remain at A587–621 with the source/YAML distinction. | **retain-current**. Selected rendered v6 p.293 shows the dated liquidity diagnostic and its caveat before the capacity calculation. |
| A609–637, A763–803, A1079–1105, entrant asset-base alternatives and consequences | Current A352–479 retains the bank-held source law, pure total-asset comparator, and YAML hybrid, then adds an explicit twenty-unit holder swap, dates the transfer at \(t+1\), distinguishes entrant effects from survivor/equilibrium responses, and works absolute wealth differences and a capacity differential. | **retain-current**. Selected rendered v6 p.293 shows the entrant laws; the more detailed holder-swap rendering is inspected in Chapter 18 below. |
| A639–674, A993–1019, A1107–1153, investment and capital-return propagation | Current A481–585 derives the normalized shock comparison, capital law, effective-capital services, and return timing. It states what a fixed written innovation isolates and what additional shock-process or full-equilibrium work it does not establish. | **retain-current**. The selected rendered v6 p.296 is legible. |
| A1155–1189 and A713–724, closure and candidate-system operator | Current A649–688 names the necessary full equation, timing/unit, steady-state/shock, observation/regime ingredients and explicitly says no newly corrected executable system has been evaluated. | **retain-current**. |
| A1191–1265, ten-item candidate requirement list and extended recap | Current A690–702 keeps the need for common preferences/propagation, the binding bank constraint, clearing, flexible-price allocation, dated payoffs, observation rules and checked regime path, while preserving the unevaluated-complete-system boundary. The old list and repeated chain are not recopied. | **retain-current** for the substantive closure conditions; **keep-omitted** for the checklist repetition. |
| A219–366, sources, notation, and coherence rules | The material is moved and compressed to current A704–852. It retains predecessor sources, rate/stock/measurement distinctions, their practical implications, and BGS additions. | **retain-current** (relocation and compression). |

One adjacent wording issue is **not a deletion loss**: current A446–451 says the
total-asset reading loads household and central-bank portfolio composition into
entrant net worth. The immediately preceding fixed-total holder swap shows the
bank-held transfer changing while the total-asset transfer stays fixed. The
later absolute-difference calculation makes the appropriate distinction more
precisely. This sentence should be **recast** to say that the total-asset law
responds to aggregate asset-value movements, while the bank-held law responds
to the bank-held base; the difference between those bases includes nonbank
holdings. The claim here is not that every holder swap moves total-asset
entrant wealth. This is an inherited formulation retained from v16, not a
passage newly removed in v7. I flagged it to the parent reviewer; no manuscript
edit was made.

### Chapter 17: historical experiments

In the active experiment portion of `T`, the v7 changes at T736 onward preserve
the numerical result and historical selector rules while adding explanations
of the proposed spell's first slack date, the contents of the exported event
vector, the family-4 exit margin, and the distinction between the strict
generic exposition and the historical equality-allowing binding test. The
v16 event-level inequality and the 74-of-145 diagnostic remain. No explanatory
or technical passage was found to have been removed without a destination.

**Disposition: retain-current.** This is a focused source-diff review, not a
new evaluation of the historical experiment or a continuous rendered read of
Chapter 17.

### Chapter 18: mathematical issues and corrections

The v16→v7/v6 changes in `P` expand the existing derivation rather than remove
its result. The capital-clock opening now limits its displayed path to the
installation channel and acknowledges other routes to marginal cost. The
investment comparison identifies the shock-coordinate convention and shows
the cancellation that yields the coefficient difference. The C.75 section
spells out the product rule and conditional Euler expansion, retains the
valuation-news qualification, and keeps the YAML scaling boundary. The bond
return section shows the linearization and cancellation from the level payoff.
These are **retain-current** expansions of the prior issue and its repair.

The twenty-unit holder-swap passage at v16 P274–285 was relocated and sharpened
in the active v6 P380–401. The current wording limits the direct numerical
effect to the next-period entrant-wealth contribution and states that total
equilibrium capacity also depends on prices, returns and incumbent wealth.
That addresses the precision concern previously raised about the passage;
there is no reason to restore the old, broader phrasing. The selected rendered
v6 p.317 was inspected and is legible. **Disposition: retain-current** for the
relocated and qualified example.

The level-derived capital return, bond derivative, and liquidity measurement
boundary remain active in v6 P103–115, P414–477, and P490–555 respectively.
No unique mathematical qualification from the compared passages was found to
be absent from the active Chapter 18 destination. **Disposition:
retain-current.** This is a targeted preservation check; it does not certify
the correctness of every source claim or repair.

## Unresolved items and audit limits

No deleted substantive passage in the inspected active Chapters 14–18 is
classified **restore** or **unresolved**: the material items checked have
active destinations, and the repetitive summaries have a stated reason to
remain omitted. The one **recast** item above is a local inherited wording
issue, not a missing passage. If its formulation is left as-is, that is a
known precision defect to carry into any later manuscript revision.

After this v6 audit, the author reported a v9 repair. I inspected only the
replacement at frozen v9 A438–465: A448–453 now says the total transfer
responds to aggregate asset value and explicitly gives the fixed-total
bank-to-central-bank transfer contrast. That source-only follow-up resolves
the named sentence concern. It is not a new v9 chapter audit or a visual
verification of v9.

Coverage is the removed/recomposed passage families in the tables, all active
v16→v7 change hunks in T and P, and the v7→v6 additions/refinements to those
same central sources. The level-sequence and three unchanged blocks were
also compared directly as recorded above. No known active deletion hunk in
those four source files remains without a passage-family disposition.
This is not a line-by-line annotation of the old and current manuscripts:
unchanged passages were not all reread, and the inactive detailed-evidence
branch of A was excluded. Other chapters' changes and all v6→v9 changes
outside the one A438–465 follow-up remain outside this audit.

The earlier central diagnosis in the monograph revision directory records
a continuous visual read of frozen v16 physical pp.192–372 (printed
pp.177–357), with physical pp.186–191 as preceding context, using ordered
page batches. That is baseline diagnosis evidence. This regression pass
does not renew that continuous-read claim for v7, v6, or v9, and does not
claim a complete current Part or whole-book read.

The review used frozen source comparisons and selected rendered pages, not a
continuous visual read of every active chapter, a full mathematical audit, or
a human-reader acceptance decision. It does not establish literature or
source correctness, scientific validity, corrected-model execution, or
whole-document readability. No manuscript source was edited.
