# Chapters 2–3 continuation: v81 result and rendered reading

Date: 2026-10-24. Latest frozen candidate: recurrence_exec_v81, 605 pages.
PDF SHA256: 0f0779f68414c6e359550b298c087ed699886cb92dca68f49a173aeff606ecce.
Comparator: frozen v78, 602 pages. Protected packaged v15 remains untouched.

## Actual reader-facing delta

Chapter 2 now explicitly retrieves the earlier asset-value example before
switching to quantities and prices, defines local deviations, and explains
valuation gains through equity funding. The scalar filter derives the error
recursion, Gaussian density product and completed-square integral. State and
parameter updating are connected without conflating their unknowns. Numbered
results and all previous numerical examples remain. The final ridge example
and transition are read together instead of leaving a lone closing paragraph.

Chapter 3 follows the 100-price/104-payoff claim into bank net worth. The
correct residual is 23.2; using tomorrow's resale denominator while applying
the rate to today's acquisition value incorrectly produces 25.3224... . The
text identifies exactly what changed and why software agreement cannot repair
that accounting error. This is explicitly a teaching example, not a new BGS
historical finding. The closing bank recap restores all symbols, derives the
binding and zero-spread cases, and returns to households selling while banks
remain at capacity. The seven review actions and six BGS questions remain.

Chapter 2 is physical 47–57 (printed 31–41). Chapter 3 is physical 58–63
(printed 42–47). Part II begins physical 64 and Chapter 4 physical 66.
Changed or reflowed pages relative to v78 are contents 7–16 and body 50–63.
The inherited three user-reported equation repairs are unaffected.

## Review performed and checks

Baseline v78 Chapter 2 physical 47–55 and Chapter 3 opening 56 were opened
individually in order. V79 physical 47–58 were then inspected individually;
v80 changed pages 56–57 and context 58 were inspected after the layout repair.
V80 Chapter 3 and Part II entry physical 58–64 were read individually.
V81 Chapter 3 physical 58–63, Part II/Chapter 4 context 64–69, and contents
7–16 were opened individually. Each final Chapter 2 page exactly matches its
actually inspected v79 or v80 rendering at 120 dpi. This is author inspection
with explicit carry, not a fresh continuous reading of the complete book.

The 32 current Chapter 2 display environments have individual body-bound
judgments in ch2_v80_equation_judgments.json (unchanged in v81). Chapter 3's
six displays have individual judgments in ch3_v81_equation_judgments.json.
Eight Chapter 2 and nine Chapter 3 deterministic algebra/arithmetic checks
pass. The 23 v78-to-v81 source-change spans have semantic dispositions. All
old numbered display bodies, labels and citations in the three edited files
remain. No economic model, data, estimate or historical computation was run.

The final build has zero LaTeX warnings and overfull boxes, with 16 inherited
underfull diagnostics. All 688 resolved internal links and 367 outline
entries have valid destinations. There are 581 exact 72-dpi body raster
matches against v78, including all 542 downstream pages after Chapter 3;
no text-equal/raster-different exception remains. Active source matches the
frozen build. Equality and build success are preservation diagnostics only.

## Decision and remaining work

Continue provisional equation/source review in Chapter 4. Physical 66–69 has
been read as entry context; its full source-grounded mathematical review has
not yet been completed. Do not mark all chapters complete from these two
bounded repairs. Comprehensive exact-source/version/errata review, cumulative
Part regression, uninterrupted whole-book reading, independent review and
human comprehension/release acceptance remain open. Sparse endings and the
frequency of schematic openings remain whole-book pacing questions. This
candidate remains provisional; no publication or accepted release is claimed.
