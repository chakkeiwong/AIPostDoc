# Chapter 14 remaining linearization teaching: v41 baseline

Date: 2026-10-23. Target: a junior macro-finance researcher who knows calculus
and conditional expectation but should not reconstruct omitted algebra or
remember definitions from distant pages. Baseline: frozen recurrence_exec_v41,
563 pages, SHA256 e4022c4698a0ddf90bec5b75e97beadde9155d3fb06fd55e1556b279c08a5158.
Edited input: source/chapter_7_source_led_archive.tex only. Primary evidence:
March 21, 2022 BGS Appendix C, source physical/printed 55–58, together with
earlier same-chapter level equations and dated normalization conventions.

## Focused skeptical preflight

Pass for bounded exposition, with C.68 held for source-convention inspection.
The baseline is the actual v41 frozen source/PDF, not remote August numbering
or the protected v15 package. Counts and build success are explanatory only.
The criterion is whether the reader can reconstruct the collection of terms,
steady shares, conditional expectation and deposit-funding derivative locally.
Preserve numbered equations, labels, citations and source/code qualifications.
Do not infer a general-equilibrium response from a local first-order example.

Material assumptions and provenance: b_i and d_b retain the existing growth
normalizations; S(gamma)=S'(gamma)=0 and positive adjustment curvature underlie
C.58; C.59 uses the existing end-period capital convention; net-worth shadows
are normalized by their nonzero steady values; deposit returns are known at
the prior information date; liquidity is an additive movement about zero.
Their smallest checks are coefficient collection, steady accumulation identity,
product derivatives and a zero-conditional-mean innovation decomposition.
These are existing model assumptions, not new calibration or defaults.

Read the source C.68 convention before making any claim about equality of
bar-beta times gamma and b_i; if unresolved, retain the equation and record
the exact uncertainty while proceeding with independent exposition repairs.
An unsupported source correction, failed algebra, wrong dating or substantive
removal vetoes that edit. Layout defects trigger same-artifact repair. No model
execution, experiments, installs, publication, commit or push. Use the existing
CPU builder under unique v42; compare the body delta, verify the source freeze,
then read every changed page and boundaries in ordered groups of at most six
at 120 dpi. Human and independent acceptance remain pending.

## Intended local changes

1. C.58: recall the current/future adjustment derivative and collect the
   coefficients of current investment before division and shock rescaling.
2. C.59: derive the surviving and new-capital steady shares and explain why
   adjustment costs vanish at first order while the efficiency shock remains.
3. C.60–C.65: recall gross output F, physical marginal product J and utilization
   elasticity before use; give the local logarithmic substitutions.
4. C.74–C.75: expose steady normalization, the product rule and conditional
   Euler expansion; define the forecast innovation before the realized equation.
5. C.76–C.77: group all funding-rate derivatives explicitly, distinguish zero
   liquidity from a percentage change, and recall the date and weights of entry.

Cold-reader questions: why does (1+b_i) multiply current investment? Where do
the two capital shares come from? Why is physical MPK different from rental
revenue? Why does the Euler equation determine an expectation rather than each
realized multiplier ratio? Where is the capital term's deposit-rate derivative?
Why does a holder transfer today first affect the stated entrant law tomorrow?

## C.68 convention resolved before editing

Primary March 2022 pp.55–56 and official RES appendix physical/printed14–15
were individually inspected at120dpi. Both define barred beta as
beta*gamma^(1-sigma_c) at C.58 and then use barred beta*gamma at C.68.
The durable historical bgs_rnk_exo.yaml lines43,166,185 instead define
betabar=beta*gamma^(-sig_c) and use betabar*gamma in the wage row and slope.
The manuscript already explains this distinction in its earlier SW-to-BGS
passage (eq:sw-to-bgs-c68). Thus the Chapter14 wording “gives the source form”
is wrong relative to the displayed reconstruction. Repair the attribution,
repeat the necessary convention locally, and preserve the numbered equation.
No new paper-error, code, or scientific conclusion is being introduced.
The official PDF is already captured with SHA256
c02de9858a64ddc39d7499ed8a83bae28442941041894082f16bca44cabe4052.
No external search is needed to settle this literal printed/code comparison;
full successor/errata review remains a separate open obligation.

## V42 initial rendered read

V42 built in29.2s,565 pages,SHA256
7fabbc7269362ea904122427be7396d66e734183e87ec3302662f6a4e83d360e.
Seventeen focused algebra checks pass. All287 numbered display environments,
289 total equation/align-family environments,300 labels and citations remain;
six unnumbered displays and886 net words were added. No scientific simulation.

120dpi individual reading, first windows:

- 262–264 entry: nominal wage growth combines real wages and inflation;
  collect the current terms without confusing the source/code discount factors.
  Exit: the reconstructed wage row uses b_i and discloses printed C.68's extra
  gamma; the household and firm results supply dated payoffs for the bank.
  The added paragraph fits on263; the earlier sparse ending persists.
- 287–292 entry: the household deposit wedge has consistent units; direct
  holdings split claims among banks and households, and efficient wages
  determine the wage gap. Investment must now determine next period's stock.
  Exit: current and future adjustment costs produce the collected investment
  coefficient, steady capital shares explain accumulation, and gross production
  supplies physical marginal product and net returns. Price/wage adjustment
  feeds these payoffs into the bank's binding constraint and shadow ratios.
  The financial opening on291 retains explanation. No clipping identified.
- 293–298 entry: current and future adjustment costs produce the collected investment
  coefficient, steady capital shares explain accumulation, and gross production
  supplies physical marginal product and net returns. Price/wage adjustment
  feeds these payoffs into the bank's binding constraint and shadow ratios.
  Exit: the constraint keeps steady weights; normalized shadows retain expected
  discounting; a conditional Euler equation leaves a zero-mean realized innovation.
  Funding-rate derivatives collect into outstanding deposits, and entrants depend
  on lagged bank holdings. The next comparison must preserve branch-specific
  weights and distinguish local coefficient effects from an equilibrium solution.
  No clipping or detached opening found. The earlier source/code/hybrid and
  zero-liquidity qualifications remain visible; the financial ending is sparse.

- 299–300 entry: the constraint keeps steady weights; normalized shadows retain expected
  discounting; a conditional Euler equation leaves a zero-mean realized innovation.
  Funding-rate derivatives collect into outstanding deposits, and entrants depend
  on lagged bank holdings. The next comparison must preserve branch-specific
  weights and distinguish local coefficient effects from an equilibrium solution.
  Exit: sign-only and timing-only differences are local diagnostics; full-total
  and hybrid entry laws use distinct steady weights. Fiscal accounting must now
  place debt service, taxes and current debt in the same dated goods units.
  The boundary pages preserve those limits and lead into fiscal accounting.
- Contents10–15 were individually read at120dpi; hierarchy and destinations
  remain legible. This is navigation reading, not a scholarly body regression.

All18 changed/reflowed pages and boundary pages have been individually read.
Navigation:672 resolved internal links,362 contents links,357 outline entries,
no invalid destinations, unchanged titles/levels. No LaTeX warnings or overfull
boxes;16 underfull diagnostics. All53 active/frozen source inputs match the
build manifest. V41→v42:547 exact body raster matches among text-equal pages,
280 full-page matches, no exceptions. This carries evidence only.

| Ledger | Result and limit |
|---|---|
| Comprehension | Local collection, shares, product rules and conditional-news step are explicit on the rendered pages. Target-reader judgment remains pending. |
| Mathematics | Seventeen focused first-order checks pass; existing numbered equations unchanged. No whole-model validation. |
| Sources | C.68 reconstruction is distinguished from both inspected printed editions; historical YAML convention is stated. Existing disagreement qualifications remain. |
| Typography | Changed pages and boundaries read individually; no clipping/detached opening confirmed. Earlier sparse endings remain for pacing review. |

Next: fiscal and shock-process sequence, then Chapter14 closure. Whole-book
source/mathematical review, August preservation, final continuous reading,
independent review and human release acceptance remain open.
