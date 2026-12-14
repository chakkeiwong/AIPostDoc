# Leeper--Walker--Yang (2008/2013) PI Technical Reading

Date: 2026-07-17

Status: `L4_CANDIDATE_CHANGING_TECHNICAL_UNIT_COMPLETE_VERSION_SPLIT_FINAL_MAIN_TEXT_CLOSED_CODE_STATIC_ONLY`

## Research Question And Evidence Contract

Question: does observing solicitation, award, obligation, and constructed
procurement-outflow dates identify when firms receive the structural fiscal news
needed by Candidate 2?

Baseline: Ramey's dated-news critique plus the official U.S. procurement-clock
unit. The promotion criterion is not another event date. It is a source-grounded
argument that the candidate design can distinguish the structural news observed
by agents from a statistical innovation in the econometrician's information set.

Promotion veto: if current and lagged observables do not span the information
that firms use, or if a proposed forecast/market proxy has no defensible
information-flow and exclusion argument, event-date local projections cannot be
interpreted as responses to a unique procurement-news shock.

Continuation veto: only corrupted source identity or loss of the technical
source/code witnesses. Neither fired. The final main text is closed, but the
analytical precursor, official final supplement, and official replication
archive supply a technically adequate and explicitly version-bounded unit.

Not concluded: that every procurement event study is invalid; that a specific
public clock is first information; that market prices or professional forecasts
are automatically valid instruments; that the paper's tax model transfers
quantitatively to procurement; or that any code result has been reproduced.

## Source Hierarchy And Reading Coverage

Final identity and headline claims come from Eric M. Leeper, Todd B. Walker,
and Shu-Chun Susan Yang, "Fiscal Foresight and Information Flows,"
*Econometrica* 81(3), 1115--1145, DOI `10.3982/ECTA8337`. The checked Wiley
main-text route is closed. The public Econometric Society page exposes the
abstract and two official attachments.

The detailed analytical reading uses the 48-page May 2008 NBER Working Paper
14028, *Fiscal Foresight: Analytics and Econometrics*. Sections 2--6 and
Appendices A--B were inspected: anticipatory evidence; the growth-model
example; information-set mismatch; generality and implications of
noninvertibility; ex-post VAR identification; formal narrative identification;
and the simulated revenue-forecast exercise. The malformed NBER PDF XRef is a
parser issue, not a missing-page claim; a separate complete Indiana working-copy
lineage was checked.

The official 32-page final supplement was read for the RBC and New Keynesian
data-generating models, calibration/estimation and observables, present-value
and Granger-causality examples, municipal/Treasury spreads, Blanchard--Perotti
and Mountford--Uhlig comparisons, and narrative simulations. The official
59-entry replication archive was inspected statically. Nothing was executed.

This hierarchy matters: equations below are attributed to the 2008 analytical
precursor, while final-model structure and implementation evidence are
attributed to the 2013 official supplement and code. Exact final-main-text
equations and table magnitudes are `not checked`.

## Claimed Target Versus Recoverable Innovation

The claimed target in a fiscal-news design is the structural innovation
observed by private agents when it changes their expectations of future policy.
The quantity recovered by a conventional finite-variable VAR is its one-step-
ahead statistical innovation conditional on current and lagged observables.
They are equal only when the observable representation is fundamental/invertible
for the agents' shocks.

The 2008 precursor makes this difference explicit in a growth model with
log utility, inelastic labor, complete capital depreciation, and an income tax.
The saddle-path solution is

\[
 k_t=\alpha k_{t-1}+a_t
 -(1-\theta)\frac{\tau}{1-\tau}
   \sum_{i=0}^{\infty}\theta^i E_t\widehat\tau_{t+i+1},
 \qquad \theta=\alpha\beta(1-\tau)<1.
\]

Perfectly foreseen implementation after (q) periods is represented by

\[
 \widehat\tau_t=\varepsilon_{\tau,t-q}.
\]

For two-period foresight, source equation (8) becomes

\[
 k_t=\alpha k_{t-1}+\varepsilon_{A,t}
 -\kappa\left(\varepsilon_{\tau,t-1}
              +\theta\varepsilon_{\tau,t}\right),
 \qquad
 \kappa=(1-\theta)\frac{\tau}{1-\tau}.
\]

Agents act on current tax news even though the tax rate changes later. A system
using only current and lagged capital and technology has moving-average matrix

\[
 M(L)=
 \begin{bmatrix}
 0 & 1\\
 -\kappa(L+\theta)/(1-\alpha L) & 1/(1-\alpha L)
 \end{bmatrix}.
\]

Its determinant has a zero at (L=-\theta), inside the unit circle because
(0<\theta<1). The representation is noninvertible in current and lagged
observables. Flipping the root gives a fundamental Wold innovation

\[
 \varepsilon^{*}_{\tau,t}
 =\frac{L+\theta}{1+\theta L}\varepsilon_{\tau,t}
 =\theta\varepsilon_{\tau,t}
 +(1-\theta^2)\varepsilon_{\tau,t-1}
 -\theta(1-\theta^2)\varepsilon_{\tau,t-2}+\cdots.
\]

Verdict: the VAR innovation is **different** from the structural news in this
source environment. It is a distributed mixture of current and past structural
news, not merely the same shock measured noisily. Consequently, an impulse
response, multiplier, variance decomposition, present-value test, or
Granger-causal ordering indexed by (\varepsilon^{*}_{\tau,t}) need not answer
the structural question indexed by (\varepsilon_{\tau,t}).

The source also shows why this is not a universal theorem that all foresight
always creates the same problem. In the simplified fixed-labor model, one-period
foresight need not create a noninvertible moving-average component; with elastic
labor, even one period can. Invertibility depends on the model, information
flow, observables, and parameters. Candidate 2 therefore needs a diagnostic and
an information argument, not a blanket citation.

## What Breaks When The Information Sets Differ

The analytical precursor and final supplement establish four distinct risks:

1. The econometrician discounts news in the wrong temporal order because the
   Wold innovation is not the innovation agents observe.
2. Estimated responses and multipliers can have wrong magnitudes and dynamics;
   exact quantitative bias is model- and information-process-specific.
3. A correctly satisfied present-value restriction can be rejected when it is
   imposed on the wrong VAR representation.
4. Granger-causal ordering can reverse even though the true structural timing is
   fixed, so noncausality in the finite observable system is not proof that a
   variable is absent from agents' information sets.

For procurement, pre-response before award or outflow is therefore necessary
evidence against those dates being first information, but absence of a visible
pre-trend is not sufficient evidence that they are surprise dates. Anticipatory
signals may be latent, diffuse, bidder-specific, or mapped into outcomes with
heterogeneous delays.

## Final-Article Model And Information-Process Evidence

The official supplement uses two data-generating models with capital and labor
tax foresight. The RBC model has a representative household, capital and labor,
proportional taxes, transfers, government consumption, and competitive
production. The New Keynesian model adds external habit, differentiated labor,
sticky indexed wages and prices, variable capital utilization, investment
adjustment costs, monopolistic competition, a Taylor rule, fiscal debt feedback,
and ten structural shocks.

The New Keynesian parameters are set to a posterior mode using 1984Q1--2007Q4
quarterly U.S. data and ten observables: consumption, investment, labor, real
wages, the nominal interest rate, inflation, capital-tax revenue, labor-tax
revenue, government consumption plus investment, and transfers. The source
estimates this mode under no tax foresight and then holds parameters fixed for
the foresight exercises. That inherited mode is a data-generating baseline, not
evidence that the same defaults are valid for procurement or industry networks.

The official code implements four information-flow hypotheses and a no-
foresight arm:

| Process | Coded tax implementation/news path | Scientific role |
| --- | --- | --- |
| I | equal weights over six quarters | smooth legislative-lag hypothesis |
| II | six quarters, with most weight in quarters 4--6 | back-loaded legislative-lag hypothesis |
| III | all implementation at quarter 8 | eight-quarter perfect-foresight hypothesis |
| IV | all implementation at quarter 2 | two-quarter perfect-foresight hypothesis |
| fallback | contemporaneous implementation | no-foresight comparator |

The sensitivity to these paths is the point. A procurement design cannot choose
one distributed-news shape because it is convenient and then treat that choice
as identified.

## Narrative Dates And Forward-Looking Variables

The source does not say narrative evidence is useless. It formalizes what such
evidence imports. A narrative classification of an "exogenous" tax change is a
hypothesis about how policy responds to current, past, and expected output,
spending, debt, and legislative news. Its causal interpretation depends on
which components are excluded and on how revenue forecasts relate to the
structural news.

The final supplement studies municipal/Treasury bond spreads. Under matching
risk and market-efficiency assumptions, the implicit tax rate is a discounted
weighted average of expected future tax rates:

\[
 \tau_T^I=1-\frac{Y_T^M}{Y_T}
          =\sum_{t=1}^{T}\omega_t\tau_t^e.
\]

This expands the observable information set and may capture fiscal foresight.
It does not make any forward-looking price sufficient by definition. The
supplement itself identifies a spanning assumption: observables augmented with
the spread must span the shocks observed by agents, and the news in the spread
must have no direct contemporaneous effect on the fiscal variables/output under
the chosen rotation. For procurement, stock returns, analyst forecasts, media,
or bidder behavior are therefore candidate information proxies. Each needs an
economic mapping, timing, spanning/relevance evidence, and a direct-effect or
exclusion analysis.

## Static Replication-Code Audit

The official ZIP passed archive integrity checks and contains separate RBC,
New Keynesian identified-VAR, and New Keynesian posterior-mode folders. Static
inspection confirms:

- `scriptIR.m` compares true model multipliers with identified-VAR multipliers;
- `invertest_abcd.m` tests whether eigenvalues of
  (A-BD^{-1}C) lie inside the unit circle, following the source's cited
  state-space invertibility condition;
- the New Keynesian mode code sets both legacy random states to 26, uses ten
  observables, and searches from ten starting points;
- model solution uses `gensys`, and likelihood evaluation uses a Kalman filter;
- there is no Dynare `.mod`, industry network, or procurement data.

The code aligns only to the aggregate tax-foresight exercises. It does not
implement Candidate 2. No numerical result was reproduced, so code structure is
implementation evidence rather than validation of the paper's magnitudes.

## Candidate 2 Decision

The procurement-clock unit established which public administrative dates and
accounting states exist. This unit establishes why those dates are not an
identified fiscal innovation by themselves.

Candidate 2 survives, but in a narrower form:

> Compare industry responses around archived opportunity/solicitation,
> award/base action, economically classified obligation modifications, and the
> constructed equal-month outflow while explicitly modeling or bounding the
> information available before each event. Use pre-response and date placebos
> as falsifiers, and use market/forecast/bidder information only as separately
> justified information proxies, not automatic instruments.

Primary promotion veto: the candidate cannot be promoted if its empirical
design labels one administrative date as the structural shock without showing
why earlier or private information is absent/controlled and why the recovered
innovation spans the relevant firm information set. A clean event coefficient
under that mismatch would be wrong relative to the claimed structural-news
target.

The smallest next discriminating literature branches are empirical methods that
try to expand or measure the information set: Fisher--Peters stock-return news,
Ben Zeev--Pappa anticipated defense-spending news, and Forni--Gambetti large-
information/fundamentalness diagnostics. They should be compared for what each
observes, assumes, and can falsify, not accumulated as generic citations.

## Decision Table

| Decision field | Status |
| --- | --- |
| Candidate | survives in narrowed form |
| Primary criterion | event feasibility established; structural-news identification not yet established |
| Promotion veto | active: administrative date cannot be relabeled as the unique information innovation |
| Continuation veto | not fired |
| Main uncertainty | firms' pre-event/private information set and whether feasible proxies span it |
| Next justified action | technically compare empirical information-set and anticipated-spending identification branches |
| Not concluded | causal validity, novelty, benchmark choice, model architecture, or authorization to build |

## Post-Reading Red Team

Strongest alternative explanation: the aggregate tax example may overstate the
practical procurement problem because granular contract events, bidder pools,
and fixed industry exposure provide much richer cross-sectional information
than the source's aggregate finite VAR. That is plausible and is exactly why
Candidate 2 is not rejected.

What would overturn the current veto: evidence that a procurement event is
unanticipated conditional on archived opportunity/bidding histories and richer
information proxies, combined with a design that shows the identified response
is stable when the information set is expanded and that the proxy has no
unmodeled direct industry channel.

Weakest evidence: the final 2013 main text is inaccessible and no code was run.
The source-version split therefore supports the qualitative identification
lesson and inspected analytical derivation, not exact final-main-text equations
or quantitative transfer to procurement.
