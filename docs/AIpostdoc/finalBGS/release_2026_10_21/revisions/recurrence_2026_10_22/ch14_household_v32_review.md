# Chapter 14 household reconstruction: diagnosis and execution

Date: 2026-10-23. Comparator: frozen recurrence_exec_v32, 552 pages,
SHA256 851278573422da0236a3ff03888ef888e8231cdb0d431bdcb9d299a472862d42.
Protected packaged v15 remains intact. The target is a junior macro-finance
reader who can differentiate utility, price a deposit and recover the wage
and direct-holding approximations locally. This is provisional author review,
not human or independent-reader acceptance.

## Rendered diagnosis

Physical 249–254 read individually at 120 dpi, following boundary 248.
Entry: Chapter 14 must now supply the source-level household and firm payoffs
before interpreting bank valuation and observed quantities.
Exit: Household valuation and portfolio costs determine asset demand, but the
reader still needs local derivative, unit and detrending steps before the
capital-return equations can be interpreted reliably.

| Anchor | Interruption | Required manuscript change |
|---|---|---|
| 14.2.1 / physical250 / P162 | Diagram describes two household types and aggregation weights; source has workers and bankers within each household | Correct the diagram and caption to occupations, shared consumption and household marginal value |
| 14.1–14.5 | i, h, curvature parameters and external habit are not explained before derivatives; minus sign is asserted | Define before use, differentiate individual choice before symmetry, show exponential chain rule and wage ratio |
| 14.6–14.9 | D means invested funds in Chapter13 but promised payoff here; real units and Euler substitution are compressed | Translate face value into current funding, give 100/102 example, show ratio of marginal utilities and known-date division |
| 14.10–14.11 | h/gamma appears after “taking logs” with no detrending or deviation definitions | Show current-trend division, stationary habit quantity, first-order differential and no-habit limit |
| 14.13–14.19 | Cost differentiation, deposit substitution, covariance and linearization weights are compressed | Show intermediate cost and weighted-return algebra, define deviations and retain deterministic-steady-state qualification |
| Physical251 | Wage heading and graphic detached from prose | Ensure grouped opening has space for explanatory prose; do not delete equations to fit |

Primary source inspected beside manuscript: durable bgs_qe_primary.pdf,
March21,2022, Appendix C.1 pp43–44, C.1–C.6, and C.57 p55; its text extract
lines2238–2330 and3017–3035. Source pages43,44,55 rendered individually at
120dpi. The source's profit symbol is a distinct stylized P: manuscript Pi is
a local transcription, not evidence that the source itself reuses inflation.
The source describes the quadratic holding cost for holdings above reference
levels; local FOCs must retain that active-region interpretation.

## Skeptical preflight before edits

Pass with controls. Baseline is the frozen v32 body, not the packaged v15 or
the original August numbering. Scope is C.1–C.6 and the already present C.57
derivation, with a boundary into firms. Preserve every numbered equation,
label, scientific verdict, source discrepancy and existing example. Add only
source-compressed local algebra. P162's false household-aggregation claim and
the profit-symbol attribution must be corrected explicitly, not preserved as
useful repetition. Only that visual definition may change in the catalog.

Assumptions: individual households take external aggregate habit as given;
positive surplus consumption and marginal value; the displayed power form
uses sigma_c different from one; positive gross growth and stationary habit
surplus; deposit return is contracted at the source's date t; active smooth
quadratic portfolio-cost region; first-order expansion about a deterministic
steady state. These come from the inspected source or the existing local
derivation, not a new calibration. Early checks: chain-rule derivatives,
deposit-unit identity, h/gamma derivative, covariance identity and holding
product rule. New numbers are illustrative, never estimates.

No source endpoint or model convention may be silently changed. A failed
identity, misattributed source claim, lost content, broken reference or unreadable
page triggers repair of this unit. No simulation, model/data edit, installation,
publication, commit or push. Use existing CPU LaTeX builder with unique v33 tag.
Compilation, page growth, counts, raster equality and self-review cannot
promote scientific correctness or comprehension. Independent whole-book and
human acceptance stay open. The revised body, source diff, focused checks and
rendered pages—not this note—provide the substantive result.

Reader questions before editing: Why does external habit create no extra
future own-consumption derivative? Where does the labor minus sign come from?
Why can a deposit cost100 and appear as102 in C.2? Why does detrending give
h/gamma rather than h*gamma? Why can the stochastic marginal value not simply
be cancelled in a risky-return expectation? Which holding response is only
a first-order approximation?

Build repair: the first v33 attempt failed because Needspace is not defined
in this document. No frozen v33 candidate was created. The failed console is
preserved as v33_first_attempt_console.log. Use the document's existing
explicit page-break convention before the wage section; no package install or
preamble expansion. Also use gamma^t directly instead of introducing G_t,
which would collide with government spending later. These are notation/layout
repairs; the checked equations and derivatives are unchanged. Rebuild v33.

## V33 substantive result and rendered review

V33 built in30.1 seconds, source unchanged during build,554 pages, PDF SHA256
2066d1b62ff28e1a9263f36a024666f91ed1c770252d21c4b78f04580da46fb4.
Nine local symbolic/arithmetic checks pass. All287 existing numbered-display
environments and300 labels in this source are unchanged. These counts include
unchanged later material; they are preservation diagnostics, not a claim that
all later mathematics has been checked. The visual catalog changes only P162.
The full366-line substantive diff was inspected: replaced short explanations
are expanded, the two false visual claims and profit-symbol attribution are
corrected, and all original display bodies and source qualifications remain.

Individual120dpi review in ordered groups:
- Physical249–254. Entry: Chapter 14 must now supply the source-level household
  and firm payoffs before interpreting bank valuation and observed quantities.
  The diagram now agrees with the source's within-household occupations.
  Definitions precede utility; external habit and the chain-rule sign are
  explained. The100/102 deposit example wraps across251–252 but remains
  readable. The wage argument occupies253 with its trend division, differential
  and numerical check together. The holding FOC now shows the substitution.
  Exit: Household marginal utility now follows from external habit, deposits
  are translated from promised payoff to current funding, and detrending yields
  the wage response. Risky asset choice still requires a marginal-utility-weighted
  payoff before its first-order approximation.
- Physical255–260. Entry: Household marginal utility now follows from external
  habit, deposits are translated from promised payoff to current funding, and
  detrending yields the wage response. Risky asset choice still requires a
  marginal-utility-weighted payoff before its first-order approximation.
  The covariance and holding product-rule passages retain exact-versus-linear
  distinctions. The existing firm equations and source/YAML qualifications
  remain. The return to bank funding on260 uses the same face-value conversion.
  Three layout defects require repair: capital-producer heading/question on256
  leaves its diagram/prose on257; price-setting opening on257 has no prose;
  wage-setting opening on258 likewise has no prose.
  Exit: Household payoffs have reached firms and bank funding consistently;
  capital investment and price/wage adjustment still need a fuller source-led
  teaching pass, and their grouped openings must first remain with their prose.

The author can reconstruct the predeclared questions from the revised pages:
external habit is taken as given individually; the labor sign comes from
(sigma_c-1)/(1-sigma_c);102 is maturity value and100 current cost; dividing
lagged consumption by today's trend gives h/gamma; covariance prevents exact
cancellation; deterministic-steady-state expansion drops that second-order
term and products of deviations. This is author evidence only.

### Skeptical preflight for v34 layout repair

Pass for three explicit page breaks before the capital-producer, price-setting
and wage-setting subsections. Frozen v33 is the comparator. These are visible
defects in the changed unit's downstream boundary, not a reason to delete or
compress content. Use existing TeX commands; no new packages or runtime. All
display bodies and prose must remain identical. Build v34 and review reflow,
contents, navigation and unchanged-page mapping. If another opening detaches,
repair it locally. A clean build or raster match cannot stand in for reading.

V34 built in26.4 seconds,554 pages, SHA256
045b6223c3e978882d08331fc547a7b1ce0d447021ae5490b5c00d5a51c05380.
The spacing-only comparison confirms all prose and mathematics unchanged.
Individual120dpi pages256–261 were inspected. The three intended openings
now retain their diagrams and prose. The following summary subsection14.2.9
has become detached on259. Under the same preflight, add one page break before
that opening and freeze v35; inspect its affected pages and contents. The
reader's exit remains: Household payoffs have reached firms and bank funding
consistently; capital investment and price/wage adjustment still need a fuller
source-led teaching pass, and their grouped openings must remain with prose.

## V35 downstream regression and final layout preflight

V35:554 pages,SHA256 c6f0c8a975d18eca6048a6fdacd34bbd1e525cab67c7b316cc35c0bf806bcac7,
30.0-second build. Individual120dpi groups259–264,265–270,271–276,277–282,
283–288 were read in sequence. The opening on260 is repaired. Two further
openings are detached: liquidity shadow value on263 and policy on268.
The inspected remainder through288 has no other detached section openings.
Equations/qualifiers remain visible; the dense macro/financial passages are
not certified as fully decompressed. The source-supported firm, investment,
price/wage and bank expansions remain the next substantive work.

Reader handoffs, retained verbatim between groups:
-259–264 exit /265–270 entry: The bank's asset wedges and funding balance
 determine capacity; liquidity has current funding, constraint-relief and
 continuation effects, which must use the same units before its shadow value
 can be differentiated.
-265–270 exit /271–276 entry: Liquidity contributes in levels even at a zero
 steady stock; policy separately chooses the notional rate, applies its floor
 and maps purchases into recorded units. The next step is to close fiscal
 accounts and carry these choices into the linear macro equations.
-271–276 exit /277–282 entry: Fiscal accounts and asset clearing close the level
 system; the habit Euler expansion then separates lagged consumption, expected
 consumption and the deposit-rate wedge. The next equations must preserve
 return timing and shock units when those level choices are linearized.
-277–282 exit /283–288 entry: The linear macro equations preserve habit, capital
 timing and shock scaling; the financial product rule must now retain steady
 weights, distinguish liquidity levels from logarithms and separate survivor
 returns from entrant transfers.
-283–288 exit: The financial derivatives explain why discount-factor timing,
 bank-held entrant assets and liquidity units change capacity and future net
 worth. Local perturbations distinguish candidate equations without certifying
 a complete equilibrium or reproducing the historical model.

V36 preflight passes for two page breaks at the observed liquidity and policy
openings. Keep all prose, equations and source qualifications. Review reflow
through the next stable page boundary; unchanged raster/text carries prior
review only. No new mathematical verdict is inferred from this layout repair.

## V36 rendered regression and remaining local defects

V36 has555 pages, SHA256
0a9035bd6501cf96e5ee2be2e44f0c239bf297d0b245046500fe101016d569e5.
Fresh individual120dpi review covered263–268,269–274,275–280,281–286,
287–289, then contents10–15. Liquidity264 and policy270 now retain opening
prose. All reviewed equations and source qualifications remain visible.
The leverage opening on266 is now detached from its explanation on267;
page269 contains only the preceding section's final three lines. These are
confirmed layout defects, not accepted pacing. Repair with the next substantive
firm/investment expansion rather than repeatedly freezing spacing-only builds.
No further detached openings were found in the inspected275–289 range.
Contents entries are legible and correspond to the inspected section starts.

Literal reader-state handoffs:
-263–268 entry: The bank's asset wedges and funding balance determine capacity;
 liquidity has current funding, constraint-relief and continuation effects,
 which must use the same units before its shadow value can be differentiated.
-263–268 exit /269–274 entry: Liquidity has separate funding, constraint-relief
 and continuation effects; its zero steady stock requires level deviations.
 The bank-capacity relation links those effects to asset holdings, before
 policy and fiscal accounts close the system.
-269–274 exit /275–280 entry: Fiscal accounts and asset clearing distinguish
 total holdings from bank holdings; the household recap now supplies the
 utility and budget used by the linear equations. The next step is to carry
 habit, return timing and capital services into their first-order forms.
-275–280 exit /281–286 entry: Habit and portfolio costs explain household
 responses; investment timing separates today's installation from tomorrow's
 services. Marginal product, rental revenue and asset return must retain
 distinct units when the remaining macro and bank equations are linearized.
-281–286 exit /287–289 entry: The financial product rule retains steady
 weights and additive liquidity; the household Euler condition determines
 discount-factor timing. Survivor net worth and entrant transfers must now
 be traced using bank-held stocks and consistent growth units.
-287–289 exit: Local discount-factor and entrant-transfer differences
 propagate through bank shadow values, but these partial derivatives do not
 establish a full equilibrium response or new numerical result.

Exact checks:515 text-equal/body-equal pages from v32,523 from v35, no raster
exceptions; full-page matches243 and256 respectively. These carry earlier
review evidence only. Navigation has672 resolved internal links,362 contents
links,357 outline entries, no invalid destinations and unchanged outline
levels/titles. Zero LaTeX warnings/overfull boxes;16 underfull diagnostics.
All active sources match the v36 manifest. These checks do not close remaining
whole-book or human acceptance. Dense firm, nominal-adjustment and later bank
passages still need substantive teaching work.
