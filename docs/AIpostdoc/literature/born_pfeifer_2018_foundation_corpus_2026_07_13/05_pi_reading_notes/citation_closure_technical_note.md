# Born-Pfeifer Citation-Closure Technical Note

Date: 2026-07-13

Status: `BOUNDED_DEPTH1_TECHNICAL_CLOSURE_COMPLETE_FOR_TABLE2_AND_DEFINITION_AUDIT`

## Closure Contract

Only imported content material to the live questions is in scope:

1. the EHL differentiated-labor and insurance structure;
2. the SGU representative-family/labor-union alternative and slope mapping;
3. an independent EHL-style wage-reset recursion witness; and
4. Gali's sticky-price/sticky-wage composite-inflation derivation.

Citation counts, abstracts, and repository popularity are not evidence. The
Born-Pfeifer working paper remains the source of the reconstructed Table 2
formula.

## Erceg, Henderson, And Levin

Source ID: `BP-EHL-IFDP640`

Accepted source: IFDP 640, *Optimal Monetary Policy with Staggered Wage and
Price Contracts*, the working-paper route to the 2000 JME article DOI
`10.1016/S0304-3932(00)00028-3`.

The model and welfare sections were inspected for the differentiated labor
aggregator, household wage setting under staggered contracts, idiosyncratic
employment, insurance, and the price/wage/output stabilization tradeoff. This
supports Born-Pfeifer's classification of the EHL mechanism. It does not
supply Born-Pfeifer's Rotemberg mapping.

Identity caveat: metadata-associated `ifdp635.pdf` is Henderson and Kim,
*Exact Utilities under Alternative Monetary Rules in a Simple Macro Model
with Optimizing Agents*. It is a rejected identity and contributes no EHL
evidence.

## Schmitt-Grohe And Uribe Direct Comparison

Source ID: `BP-SGU-COMPARE-W12740`

Accepted source: NBER Working Paper 12740, *Comparing Two Variants of
Calvo-Type Wage Stickiness*, DOI `10.3386/w12740`.

Sections 2.1-2.2 and the wage-Phillips-curve comparison were inspected. The
SGU model has a representative family supplying homogeneous labor through
monopolistically competitive unions; the EHL model has differentiated
households supplying differentiated labor. The paper derives identical
first-order wage-PC form only after setup-specific stickiness parameters are
mapped to the same empirical slope. This supports the insurance-factor branch
and warns against comparing equal Calvo probabilities as equal slopes.

## Schmitt-Grohe And Uribe Medium-Scale Model

Source ID: `BP-SGU-MEDIUM-ECB612`

Accepted source: ECB Working Paper 612, *Optimal Fiscal and Monetary Policy in
a Medium-Scale Macroeconomic Model*. The published article DOI is
`10.1086/ma.20.3585431`.

Section 2.1 was inspected. Labor decisions are made by a central union within
the household, labor varieties are supplied to differentiated markets, and
the household has complete nominal state-contingent assets. The paper
explicitly contrasts this structure with differentiated-household models that
need insurance against employment heterogeneity. This is the source-grounded
SGU institutional block used by Born-Pfeifer.

Identity caveat: DOI `10.1086/ma.20.3585424` resolves to a Primiceri comment,
not this model. It is rejected metadata.

## Sbordone

Source ID: `BP-SBORDONE-IJCB2006`

Accepted source: official IJCB copy of *U.S. Wage and Price Dynamics: A
Limited-Information Approach*, September 2006.

Sections 2.2-2.3 were inspected for differentiated labor suppliers, random
wage-reset intervals, partial indexation, the forward wage-reset condition,
and the resulting wage-inflation equation. It is an independent EHL-style
recursion witness, not the source of the Table 2 cost mapping.

Identity caveat: guessed `FEDS.2006.11` is Allen, Caaretti, and Marquez,
*Credit Market Competition and Capital Regulation*. It is rejected.

## Gali Chapter 6

Source ID: `BP-GALI2015-CH6`

The local second-edition textbook study copy was inspected at printed pp.
173-174 and 187. Equations (18) and (20) have real-wage-gap coefficients
`+lambda_p` and `-lambda_w`. Cross-weighting them by `lambda_w` and
`lambda_p` yields equation (36) and cancels the real-wage gap. This is the
mathematical comparator for the composite-definition audit.

The textbook does not establish which nonlinear target Born-Pfeifer intended
or whether the 2025 corrigendum is wrong. It establishes the equation (36)
cancellation property only.

## Primitive Sources And Depth 2

Calvo (1983) and Rotemberg (1982) are retained as primitive provenance through
stable metadata. No primitive formula is imported directly from them into the
Table 2 implementation; Born-Pfeifer gives the complete local derivation.
Their full technical rereading would not discriminate the present branches.

No depth-2 source is currently required. Reopen closure if runtime exposes a
solver, welfare, calibration, or nonlinear-target ambiguity that changes the
comparator or interpretation. This is not a comprehensive literature review.

## Closure Decision

| Branch | Technical status | Identity status | Remaining impact |
| --- | --- | --- | --- |
| EHL mechanism | sufficient for current mapping interpretation | IFDP 640 accepted; 635 rejected | no Table 2 blocker |
| SGU mechanism | direct comparison and medium-scale blocks inspected | W12740 and ECB612 accepted; wrong DOI rejected | no Table 2 blocker |
| Sbordone recursion | targeted sections inspected | IJCB accepted; FEDS route rejected | explanatory only |
| Gali composite | equations (18), (20), (36) directly inspected | local textbook hash pinned | redirects Table 4 design |

