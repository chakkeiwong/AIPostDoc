# Chapter 16: content-preserving consolidation map

Scope: only the `\ifdefined\bgsrendercandidatespecifications` block in
`source/part_iv_candidate_and_evidence_archive.tex`, ending at its first
`\fi`. Root owns manuscript edits. This note maps existing content; it is
not a new mathematical/source audit or a candidate-PDF review.

Comparators inspected only as needed: Chapter14 in
`source/chapter_7_source_led_archive.tex` (**C14**) and Chapter15's
`\bgsrendercandidatebranches` block in
`source/part_iv_candidate_and_evidence_route.tex` (**C15**).
Heading strings and equation labels below are the authoritative edit markers;
line hints reflect the live source during review and can move during root edits.

## Governing change

Give Chapter16 one distinct job: **show how a change must propagate through
dated valuation, accounting, capacity and measurement relations together**.
Chapter14 already derives the source system; Chapter15 identifies which
differences are source errors, historical-code departures or controlled
comparators. Chapter16 should use those results, recalling the needed equations
locally, rather than introduce the conflicts a third time.

The room recovered from repeated openings should support actual substitution,
one-date-versus-two-date counterexamples, and the joint capacity calculation.
No shortening target follows from this map.

## Exact blocks to consolidate

| Current Chapter16 block | Existing primary teaching home | Concrete treatment |
|---|---|---|
| Opening `\readerbox`, `\wherebox`; sections **From Equation Differences To Specification Requirements**, **How The Alternative Specifications Are Constructed**, **The Candidate Tree In Plain Language** (through **What resolves an ambiguity.**; roughly1–218) | C15 opening, **What The Source Evidence Narrows Down**; its bank/entry/investment/bond/liquidity sections already identify first consequences | Replace the procedural restart, repeated candidate diagram and issue table with two paragraphs stating the joint dated question. Retain the distinctions among wrong derivatives, historical code and genuine comparators in one short reminder. Begin a calculation immediately. |
| **What Is Inherited**, **Notation Harmonization For The Delta**, **Coherence Rules That The Delta Must Preserve**, **BGS-Specific Additions** (roughly219–366) | C14 **BGS Composition Statement**, **BGS Policy, Lower Bound, QE, And Measurement**, and the source-led financial/macro blocks | These are reference maps, not a new derivation. Retain their complete unique mappings in one existing lookup location or consolidated reference table. In the main chapter repeat only the symbols and result needed by the next calculation. Preserve the lower-bound coordinate/intercept conversion, bank-held/total distinction, nominal/real liquidity map and `4Y` purchase-measurement denominator. |
| **Delta Equations** (367–423) | C14 labels `eq:bgs-bank-balance-sheet`, `eq:bgs-incentive`, `eq:bgs-capital-demand`, `eq:bgs-shadow-rule`, `eq:bgs-zlb-linear` | Reuse the balance sheet, incentive and capacity equations as local reminders in the joint bank-capacity section. Keep the coefficient formulas and the assumption `lambda_k > nu_k` with interior holdings. Move the notional/actual policy pair to the final propagation into policy and observations; it must lead to an explicit dated consequence rather than another definition. |
| **Ambiguities That Must Stay Visible**; **How Ambiguities Generate Economic Interpretations** including **Plain-Language Map Of Live Economic Issues** and its five issue paragraphs (424–561) | C15's six conflict sections and closing classification | Fold their distinct qualifications into the relevant calculations. Remove the repeated table-led introduction. In particular, neither a positive Euler derivative nor logging a zero-reference stock is a permissible alternative; retain these direct verdicts. |
| **Coherence Tests For Economic Interpretations** (562 onward), paragraphs **Intermediary discount-factor consistency.** through **Liquidity consistency.** | C14 `eq:bgs-linear-shadow-values`, `eq:bgs-c75-product-rule-expanded`, `eq:bgs-c76-row-by-row-expanded`, `eq:bgs-c77-bank-held-expanded`; C15 already derives the individual conflicts | This is the useful starting material. Keep the same Euler equation at `t-1` and `t`, then substitute into the three shadow-value rows. Keep aggregate net worth and leverage for the next section. Use the capital and liquidity equations to expose current versus inherited effects. Do not restart the printed-versus-corrected derivation. |
| **System-level branch test.** and opening of **Issue Consequences Written As Equations** | C15 closing; C14 full-system sections | The `mathcal M(E,T,S,O)` display names ingredients but computes nothing. Retain its complete-equations/timing/steady-state/shock/observation requirements in the closing paragraph or a reference note. It need not interrupt the calculations. |
| Under **Issue Consequences**, paragraphs **The bank's discount factor and the deposit-return term.**, **The asset base used to capitalize new bankers.**, **The long government-bond payoff convention.**, **Liquidity level, log, and measurement boundary.**, **The investment shock in the capital accumulation law.** | C15 labels `eq:reader-branch-sdf-standard`, `eq:reader-branch-sdf-printed`, the three `reader-branch-entrant-*` laws, `eq:reader-branch-bond-linear`, `eq:reader-branch-liquidity-measurement`, `eq:reader-branch-investment-bgs`, `eq:reader-branch-investment-sw` | Use brief local restatements of the selected equations before propagation. Preserve every distinct comparison and source status in the primary teaching home. Chapter16 need not repeat the full source dispute and numerical illustration. The general sign-conversion relation `eq:branch-c79-boundary` adds notation generality, but C14 `eq:bgs-bond-coefficient-boundary` already teaches its substantive point. |
| **Which distinctions remain substantive.**; **How the choices propagate.** | C15 closing; C14 **A Local Test For Discount-Factor And Entrant-Net-Worth Choices** already derives shadow-value and entrant differences plus their meeting in capacity | Fold the distinction table into the short opening reminder. Keep the propagation equations where used, but do not claim that their derivatives are new relative to C14. The third derivative in `eq:branch-l64-propagation` is already implied explicitly by C14 `eq:c75-delta-nun`. Retain the common-innovation and branch-specific-steady-wealth qualifications. |
| **C.62: capital-return timing and effective-capital guard.** | C15 **Keep the capital return on its proper clock** and C14 capital-payoff derivations | Recall the corrected payoff, service timing and gross/net-output scale beside the investment-to-next-period-return chain. Keep the utilization FOC cancellation and historical compact-row non-equivalence; do not repeat the entire dispute after the reader has already followed the same calculation. |
| **Printed Appendix C versus full YAML boundary.**, **What A Candidate Model Must Preserve**, **Where The Derivation Still Stops** | C14 **Why The Post-C.96 Rows Are Not Optional**, **Full-System Rows As Mathematical Commitments**; C15 closing | End with one concrete account of what remains to close: flex allocation/output gap, helpers, observables, regime solution, steady-state normalization and shock laws. Keep source-led and historical-code identities separate. Replace multiple future-program recaps with a direct bridge: the next chapter's historical runs evaluate their named old equations, not these unevaluated corrections. |

## Expressions that must not be lost

The most distinctive explicit calculations in Chapter16 are grouped under
**C.79 and liquidity propagation diagnostics.** (currently around880–1003).
Preserve them in the new main argument, together with their fixed-other-term
conditions:

1. `eq:c79-delta-fiscal`: the **current** inherited debt-service change
   `(R^b Q^b B / gamma) Delta r^b_t`, with its positive expenditure meaning,
   before induced bond-price, bond-stock and tax movements. Pair it with
   `eq:c79-delta-bond-shadow` and `eq:c79-delta-gzspread`, which depend on
   the **expected next-period** return. C15 teaches those latter two; the
   fiscal display makes their different clocks explicit.
2. `eq:liq-direct-observable-error`: `(1-Y) tilde L_t` is a numerical
   conversion-error expression in one fixed unit system. Preserve its warning
   that it does not subtract a dimensionless one from physical output.
   Define `eq:liq-unit-residual` first. Keep current capacity
   `eq:liq-incentive-unit-error` beside lagged retained earnings
   `eq:liq-networth-unit-error`, with **theta/gamma**, its survival/trend
   explanation and the real-versus-nominal measurement conversion.
3. `eq:liq-shadow-lambda-derivative` and `eq:liq-shadow-rho-derivative`:
   retain the literal historical YAML helper
   `eq:liq-shadow-repeat-branch-chapter`, its nonzero denominator and
   fixed-other-quantities assumptions immediately before differentiating.
   These are partial derivatives of that historical helper, not total
   equilibrium derivatives or derivatives of source C.38. C14 and C15 already
   distinguish those fixed points; repeat that distinction briefly here.
4. `eq:c79-liq-zero-diagnostic`: retain **both** the current and expected-next
   bond-return conditions, and **both** current and lagged liquidity-unit
   conditions. The subsequent counterexamples are the payoff of the chapter:
   zero current bond error leaves its future expectation unrestricted; zero
   current liquidity error leaves inherited retained-earnings error
   unrestricted. Do not compress these to one undated zero-error statement.

Other equations are useful local reminders rather than novel findings:
`eq:coherence-c75-shadow-system`, `eq:coherence-c77-aggregate-net-worth`,
the capital-service timeline, `eq:branch-l68-difference`,
`eq:branch-eq8-difference` and the capacity coefficients. Preserve these where
they carry the joint argument. In particular, **bank leverage remains bank-held
assets divided by bank net worth even under a different entrant transfer law**;
changing that law requires a financing counterpart and its own steady state,
not a redefinition of leverage. The displayed leverage product includes `N_Y`;
there is no established missing-factor defect.

## Proposed teaching order

1. **One return must serve the same dated contracts.** Open by recalling the
   deposit Euler at `t-1` and `t`, including realized valuation news. Substitute
   the shifted condition into the three bank shadow-value rows. Then use the
   bond-return difference to contrast current fiscal spending with expected
   next-period valuation and spread. The bond's settled positive derivative
   is a premise; do not reopen it as a free choice.
2. **A balance-sheet change has an inherited consequence.** Recall the real
   liquidity/share conversion and current capacity equation. Derive the
   current capacity residual and next-period retained-earnings residual from
   the same level error. Show the two zero-current-error counterexamples and
   derive the paired dated conditions. Keep the inequalities/nonzero
   assumptions with the equations.
3. **Returns, entrants and capital meet in bank capacity.** Recall
   `N n_t = N_e n_e,t + N_n n_n,t`, bank-held leverage, and the capacity
   decomposition. Add the entrant-law absolute-wealth difference to the
   surviving-bank contribution. Trace the same written investment innovation
   through end-of-period installed capital, next-period services, capital
   payoff and the capital shadow value. Distinguish this direct local loading
   comparison from a fully solved equilibrium or a rescaled shock process.
   C14 `eq:c75-c77-aggregate-networth-delta` and
   `eq:c75-c77-leverage-surface-delta` already provide the combined equations
   worth repeating here with explanation.
4. **Persistent liquidity and closure.** Differentiate the named historical
   helper as the final example of a coupled coefficient. Explain which
   induced multiplier/value movements are excluded from its partial
   derivatives. Finish with the concrete unresolved full-system requirements
   and the historical-computation boundary once. The next chapter can then
   answer which of its older, named systems was actually computed.

Preservation checks for root: trace each removed display to its retained
teaching home; retain or update all referenced labels; keep unique
qualifications with the equation they constrain; preserve citations and
source/YAML/comparator distinctions; inspect the resulting complete Part.
Successful consolidation is an intelligible joint calculation, not fewer
pages, fewer equations, or a new checklist.
