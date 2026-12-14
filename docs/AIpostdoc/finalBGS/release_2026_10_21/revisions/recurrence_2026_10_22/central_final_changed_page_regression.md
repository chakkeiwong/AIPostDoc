# Central final-build changed-page regression

Date: 2026-10-23. Reviewer: `/root/ch18_19_independent_review`.

## Bound candidate and scope

The inspected candidate is v13:

`build_evidence/recurrence_exec_v13/bgs_release_candidate_2026_10_21.pdf`

SHA256: `08eb8c1f8d31d2ec26074b4d9a91b33f91bd5c417671d962d1fb7e022003bd54`.
The PDF has 532 physical pages. The v10-to-v13 page map identifies changed or
reflowed central pages 230, 235–246, and 317–323. This scoped regression
inspected the two windows with adjacent pages: physical pp.229–247 and
316–324, as individual normal-resolution images, in groups no larger than six.
It is not a second continuous read. The continuous v10 record remains
`central_v10_continuous_regression.md`.

The question is whether the changed material preserves the mathematical
exposition and source boundaries found in v10, and whether the final rendered
pages introduce local reading or layout defects. The page map is navigation
evidence only. It does not establish that a body survived, rendered legibly, or
remains understandable. The scope is limited to these central pages; no source
code, model, or scientific result was audited, and this is not human acceptance.

## Rendered regression

### Chapter 14, physical pp.229–247

The household utility, budget, and deposit Euler equations remain legible and
in sequence. The labor supply derivation retains the trend-adjusted habit
denominator and derives the household efficient wage before defining the wage
markup. The direct-holdings FOCs retain their expected payoff and adjustment
cost terms, and the local covariance qualification remains attached to the
first-order expected-return form.

The capital section preserves the physical sequence from investment to
installation, next-period services, and payoff. Gross-output and fixed-cost
conventions remain explicit. The investment shock enters both its FOC and
accumulation law; the matched-written-shock comparison is clear about which
normalization is held fixed. The price and wage Phillips derivations remain
readable through the Kimball demand step, reset-price aggregation, and the
explicit wage markup sign. The wage equations and real-price convention lead
into the bank block without an unexplained change in the economic objects.

The household and firm outputs are gathered before the bank equations use
them. The new opening of the bank block names the purchase question, then gives
the SDF, deposit return, direct-holding spreads, and efficient wage before the
firm payoff rows. The continuation value, surviving and entrant net worth,
balance sheet, incentive constraint, value-function guess, and portfolio FOCs
are then developed in order. The liquidity shadow-value derivation retains
the current funding effect, the constraint-relaxation effect, and persistent
continuation value as separate components. It states why an additive level
state is needed around zero, maps that state to the GDP-scaled observation, and
returns to the source C.38 row and its sign. The level leverage relation then
shows how bonds and liquidity shift the bank's capacity surface. The binding-
neighborhood assumption remains explicit before the text identifies the
interpretations that the equation rules out.

The first-order narrative is intact across the edited pages, and no equation
or section heading was clipped in the inspected images. Two local presentation
costs remain:

- Physical p.231 is unusually sparse, with the efficient-wage equations and a
  short sign explanation at the top and substantial unused page below before
  direct holdings begins on p.232. This is a visible page-turn cost; it is not
  a missing-equation finding.
- Physical p.246 contains only the short closing paragraph that carries three
  interpretive questions into the leverage discussion, leaving most of the
  page blank before section 14.4 begins on p.247. It is a pronounced orphaned
  bridge page. The paragraph is useful, but its placement interrupts the
  chapter and could be pulled onto the preceding page or kept with the next
  section.

Notation also remains locally qualified but overloaded. On physical p.230,
equation (14.6) uses `\Pi_t` for profit transfers to households. On p.235 the
same glyph is defined as gross inflation, `P_t/P_{t-1}`, and the text explicitly
says this use differs from the profit transfer in (14.6). Thus the v13 fix
removes the earlier false promise that `\Pi` consistently denotes profits,
and gives the reader a local distinction, but reusing one symbol for two
objects still imposes avoidable recall burden. A separate profit-transfer
symbol would remove that burden if it can be introduced without conflicting
with source notation.

### Chapter 17, physical pp.316–324

The repeated four-question list has been consolidated. The worked matched-point
example remains: the reported 0.05 likelihood residual is separated from the
prior contribution, and the prose limits it to one declared point. The 7.94
investment replay example also remains and is explicitly described as evidence
that the number is present in the released object, not evidence that the model
independently selected the supplied regime mask.

The formerly ambiguous regime summary now names the **historical restricted-B16
paths generated under the official masks** and says that they do not receive
exact acceptance from the tested pydsge selector. The next page's historical
diagnostics specify the mask families, fallback flag, event-vector search,
tested grid, and comparison scope. It states directly that the result does not
classify the stored author counterfactual arrays and does not establish that
every possible exact lower-bound path is absent. The Part IV summary repeats
the restricted-B16 scope and the same limits. The D140 replay remains a
separate calculation. The earlier risk of implying that B16 diagnostics
classify the stored author arrays is resolved in the rendered candidate.

The covariance-floor discussion and Part IV findings remain visible and
coherent after the consolidation. Physical p.324 opens Part V as before. No
clipping or new local mathematical defect was found in these pages.

## Verdict and limits

The v13 changed pages preserve the reviewed equations and intended source,
historical-code, and computed-evidence distinctions. The Chapter 17 scope
repair is effective, and its worked examples survive. The main remaining local
presentation concerns are the two sparse Chapter 14 pages and the overloaded
profit/inflation `\Pi_t` notation. They warrant editorial attention but do not
invalidate the Chapter 14 derivations or Chapter 17 evidence classification.

This conclusion covers only the rendered windows listed above. The prior v10
continuous read covers physical pp.187–354 of v10, not all pages of v13. The
v13 PDF build report is not a substitute for review of the rest of that build.
Other agents' scoped reviews, the source-level audit, and whole-book transitions
must be reconciled separately. Human reader judgment remains pending; no
whole-book readability acceptance, source-mathematics certification, corrected
model validation, or publication readiness is claimed.
