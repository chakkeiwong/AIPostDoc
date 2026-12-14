# Chapter 12: v28 rendered review and v29 repair preflight

Working PDF: `build_evidence/recurrence_exec_v28/bgs_release_candidate_2026_10_21.pdf`,
548 pages, SHA256
`1beeebe4f60dac9535ba4c8b5aa2099f5aef3aff5beaa51f6fe24492109efe4d`.
Physical pages below were opened individually at 120 dpi in ordered groups of
at most six. This is author review, not independent or human acceptance.

## Reader-state record

- **207–212 (prior continuation's retained observation).** Entry: solved spell
  maps require economically defined rate, bank, purchase and observation
  equations before filtering or empirical claims. The new state dimensions,
  scalar covariance calculation, 8→9 example and ensemble conditions are locally
  explained. Section 12.4's heading/diagram ends 211 while its first prose begins
  212. Exit: the filter can update a declared latent-state model but cannot settle
  its economic definitions. Household saving prices tomorrow's payoff with the
  SDF; the bank next needs the correctly dated capital payoff and a financing
  constraint that makes ownership matter. This record is inherited, not a new
  page read in the resumed continuation.
- **213–218.** Entry: the filter can update a declared latent-state model but
  cannot settle its economic definitions. Household saving prices tomorrow's
  payoff with the SDF; the bank next needs the correctly dated capital payoff and
  a financing constraint that makes ownership matter. The bank FOCs, return-date
  translation, partial payoff derivatives and two liquidity channels follow in
  order. The YAML helper needs a local reminder of growth, risk aversion and the
  code's deposit return/continuation weight. Section 12.6's heading/diagram is
  detached at 216–217. The AR(2) fixed point, GDP conversion and 20-unit seller
  comparison remain distinct and useful. Exit: a purchase changes bank capacity
  through the seller allocation; investment, inflation and consumption then
  depend on the dated payoff, marginal cost, actual rate and resource constraint.
- **219–224.** Entry: a purchase changes bank capacity through the seller
  allocation; investment, inflation and consumption then depend on the dated
  payoff, marginal cost, actual rate and resource constraint. The source-family
  overview and missing closure explain why an observed series does not define
  a complete model. The auxiliary household budget now names its units,
  multipliers and positive shock factors; its bond and capital derivatives are
  reconstructable. The firm example still assumes retrieval of A, alpha and
  Phi. Exit: the household and firm choices define correctly dated marginal
  payoffs; price adjustment and bank financing determine how those payoffs
  propagate, under the explicitly simplified teaching assumptions.
- **225–230.** Entry: the household and firm choices define correctly dated
  marginal payoffs; price adjustment and bank financing determine how those
  payoffs propagate, under the explicitly simplified teaching assumptions. The
  expanded price-index substitution reaches the Phillips curve without an
  omitted step. Auxiliary theta and lambda are distinguished from BGS symbols.
  Price/liquidity openings stay together but lack vertical space above their
  minipages. The C.69–C.85 opening is detached at 229–230. S and its ownership
  superscripts, and the c/l/deposit-wedge terms, need local definitions. The
  level/log distinction, source qualifications and innovation scaling remain.
  Exit: a linear coefficient or shock name acquires meaning through its level
  equation, units, timing, economic recipient and observation rule.
- **231–236.** Entry: a linear coefficient or shock name acquires meaning
  through its level equation, units, timing, economic recipient and observation
  rule. The machine, 170/100 entrant base, shock-placement and nominal-coupon
  examples teach different consequences and remain. Sigma now names survival
  after theta did so; two separate examples reuse kappa for different roles.
  Define those translations before use. The source-specific questions and
  mandatory-correction distinction remain intact. Section 12.12 stays together;
  236 contains only the last three lines, a pacing limitation rather than a
  reason to cut the conclusion. Exit: Chapter 13 can follow a specified seller
  transaction through the equations; Chapter 14 must establish exact source
  relations and distinguish the unresolved code departures.

## Scoped repair decision and skeptical audit

Use frozen v28 as comparator. Keep 12.3, 12.4 and 12.6 openings with their first
paragraphs; the 12.3 first paragraph had only two lines after its diagram in
the retained read. Group the C.69–C.85 opening with its first explanation and
add normal paragraph spacing before the existing grouped price/liquidity
openings. Add the named local definitions in the three active Chapter 12 inputs.
All equations, examples, labels, citations and substantive qualifications remain.

The YAML `parafunc` block explicitly defines gamma, betabar, R, OM and NU_CBL
(durable `bgs_rnk_exo.yaml`, lines 162–204); BGS Section 2.1 identifies sigma_c
as relative risk aversion. Source C.52–C.54 supplies the consumption/labor and
deposit-wedge roles. The remaining definitions identify quantities already in
the local illustrations, not a new BGS equation or parameter choice.

Skeptical verdict: pass for this bounded repair. No old equation number or
package replaces the actual v28 baseline. No page count, compiler success,
surface score or raster match is a reader-acceptance criterion. Definitions
must not equate source and code continuation weights without derivation, or
confuse the two kappa roles. Preserve all numbered displays and inspect the
semantic diff, not only counts. Layout repair can move later pages; rebuild
as v29, read every changed/reflowed page with adjacent context, check contents
and destinations, and compare raster carries. A changed equation, unsupported
definition or new detached opening triggers repair. The artifacts answer local
reconstructability and preservation only. Whole-book source/mathematical work,
continuous final reading, independent review and human acceptance remain open.

No economic model, data, estimate or historical run is changed or executed.

## V29 regression and next layout repair

V29 builds from unchanged source in29.8 seconds:549 pages, SHA256
`ef9441c2062c617d264addc3d842d98d6393fc3800ee9ab52b711782310c2a2b`.
The semantic v27→v28 and v28→v29 source diffs were read: definitions move
before use, the covariance/price/bond steps expand existing endpoints, source
AR(1)/code AR(2) remain distinct, and the only deleted phrases are two
administrative lead-ins. No substantive qualification or example is removed.
The final v29 production reminder specifies gross-output elasticity; the
capital-claim reminder identifies K as the physical stock in the timing case.

V29 physical208–237 were freshly read at120dpi in five ordered groups:

- **208–213.** Entry: a solved candidate needs defined economic rates and
  observations. The actual/notional/observed distinction and spell conditions
  lead into the fully grouped filter opening. The scalar covariance and vector
  rank conditions remain. Section12.4 is now intact, but the minipage's last
  line crowds the following paragraph. Exit: household pricing and the capital
  clock supply the payoffs that bank financing must value.
- **214–219.** Entry: household pricing and the capital clock supply the
  payoffs that bank financing must value. Bank derivatives, date translation,
  liquidity channels and the source/code helper distinction remain. Growth,
  risk aversion, R and OM now have local meanings. Section12.6 is intact but
  has the same cramped boundary. The purchase example and macro signs remain;
  reflow now detaches12.8's opening at219–220. Exit: the seller allocation
  connects bank capacity to the three macro signs; source families must retain
  those dates, holdings and units.
- **220–225.** Entry: the seller allocation connects bank capacity to the
  three macro signs; source families must retain those dates, holdings and
  units. The12.8 first explanation is on220, confirming the detached opening.
  Shock destinations, closure and auxiliary budget remain. Production now
  explicitly names productivity, gross-output elasticity and fixed cost.
  Exit: the correctly dated marginal payoff is ready for price propagation
  and constrained bank valuation.
- **226–231.** Entry: the correctly dated marginal payoff is ready for price
  propagation and constrained bank valuation. The price substitution and bank
  FOCs remain complete. The liquidity and C.69–C.85 openings are intact but
  need normal spacing after the grouped prose. Ownership superscripts and
  consumption/deposit-wedge meanings are now locally retrievable. Exit: the
  model's state laws, first-order coefficients and observations must all retain
  the same definitions when comparing conventions.
- **232–237.** Entry: the model's state laws, first-order coefficients and
  observations must all retain the same definitions when comparing conventions.
  Survival sigma and the two kappa roles are now explicit. All six examples,
  seven source questions and the conclusion remain. The sparse last page is
  retained rather than shortened. Exit: Chapter13 can follow a specified
  seller transaction through the equations; Chapter14 must establish exact
  source relations and distinguish the unresolved code departures.

Surface diagnostics for the three v29 inputs were inspected. All three
reported missing reference targets are defined in other active chapters and
resolve in the compiled PDF. The two repeated-word reports arise from masking
inline equations ("and [equation] and"), not duplicated words in the prose.
Unnumbered displays are local algebra or causal chains and need no new number;
unused local labels are harmless. Retain the56-word parallel sentence listing
which economic relation changes: its clauses are short, concrete and visible
in the inspected page. These diagnostic dispositions are not a style score
or a mathematical verdict.

Skeptical preflight for v30: pass. V29's source is frozen. This repair changes
only local spacing and grouping in the two Chapter12 inputs: use a normal
skip before grouped headings and after their paragraphs, and group the
remaining diagram openings in this same reflowed chapter (bank constraint,
equation families, shock destinations and closure). This addresses the
observed cascade without a global document-style change. Preserve every word,
equation and reference. Check the literal source after removing only the
specified layout commands, then rebuild and inspect changed pages, section
boundaries, contents and destinations. A new layout defect triggers repair;
a larger page count does not. No economic or scientific claim is being changed.
