# Industry-DSGE Monetary Identification And Observable Subpass

Date: 2026-07-18

Status: `COMPLETE_NARROW_AND_DEFER_MONETARY_BRANCH_NO_BUILD`

## Scientific Decision

Determine whether the monetary-response program nominated by the manual
authoring pilot is a viable competitor to the completed L4 recommendation of a
common-treatment fiscal-procurement price--wage--quantity study.

The monetary candidate is:

> After an identified monetary-policy disturbance, can industry prices,
> quantities, employment or wages, and investment distinguish nominal
> rigidity, production-network propagation, and real adjustment margins?

This subpass does not select a DSGE benchmark. It decides whether the empirical
target is coherent enough to retain, narrow, or reject before any model work.

## Reader Contract

Reader: a macroeconomist or advanced graduate student deciding whether this
repository should pursue the monetary branch.

After reading the decision chapter alone, the reader must be able to explain:

1. what shock each empirical monetary source actually identifies;
2. which industry, price, quantity, labor, and investment objects are observed;
3. whether those objects can be aligned in one defensible industry panel;
4. which mechanism comparisons are identified versus descriptive;
5. what old recursive VAR/FAVAR designs establish and fail to establish;
6. what a modern shock design would repair and what it would not repair; and
7. whether the monetary program should be retained, narrowed, or rejected
   relative to the fiscal L4 recommendation.

## Bounded Evidence Set

Existing technically read sources:

- Bouakez--Cardia--Ruge-Murcia (2009);
- Nakamura--Steinsson (2010);
- Barsky--House--Kimball (2003/2007);
- Pasten--Schoenle--Weber (2017);
- Rubbo (2023);
- Cantelmo--Melina (2020/2023);
- Baqaee--Farhi (2020/2022);
- Ottonello--Winberry (2020);
- BEA input--output methods.

Activated deferred empirical comparators:

- Dedola--Lippi (2005), five OECD countries;
- Peersman--Smets (2005), euro-area industries;
- Boivin--Giannoni--Mihov (2009), disaggregated U.S. data.

A modern monetary-identification source may be added only if it directly
changes the shock contract used in the decision. Broad monetary-policy or
industry-literature expansion is out of scope.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is there a source-grounded, feasible identified industry monetary-response vector capable of discriminating nominal, network, and real mechanisms? |
| Comparator | The completed fiscal-procurement L4 recommendation, not a generic one-sector NK model and not the monetary pilot's nomination as a presumed winner. |
| Primary criterion | A coherent tuple exists for shock, information set, industry universe, outcome vector, frequency, sample, and nested mechanism comparison, with named evidence for every component. |
| Retention veto | The best available shock and observable panels cannot be aligned without changing the estimand; existing empirical designs only identify model-dependent innovations; or the proposed cross-sectional mechanism variables are jointly endogenous and no defensible comparison is available. |
| Narrowing trigger | A credible shock and some outcomes exist, but the full price--wage--quantity--network vector or three-way structural decomposition is unsupported. |
| Explanatory only | Paper counts, source age, citations, public-code existence, clean compilation, page count, and visual polish. |
| Not concluded | Causal mechanism ranking, novelty, benchmark choice, data readiness, model architecture, calibration, estimation readiness, or scientific correctness. |
| Artifact | One standalone reader-facing LaTeX/PDF decision chapter plus one consolidated result. |

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| U.S. industry setting | pilot and BEA corpus | data availability silently selects the question | compare U.S. BGIM objects with OECD/euro-area designs and current U.S. series | hypothesis |
| high-frequency surprise as preferred modern shock | Ottonello--Winberry | information/path news or quarterly aggregation changes the shock | inspect shock window, information controls, and outcome-frequency mapping | strong candidate, not default |
| production industries as unit | existing dossier | CPI categories, industrial production, BEA industries, and firms do not concord cleanly | build a conceptual concordance and mark losses rather than asserting a merge | hypothesis |
| full response vector | Baqaee--Farhi and pilot | no one source/sample measures all outcomes consistently | distinguish core, optional, and unavailable outcomes | hypothesis under test |
| nested mechanisms are separable | pilot synthesis | rigidity changes network centrality and real margins correlate with industry composition | require interactions and falsifying patterns, not additive causal coefficients | structural hypothesis |

## Skeptical Plan Audit

- **Wrong baseline:** the monetary pilot is a nomination, while the completed L4
  fiscal packet is the current recommendation. The decision chapter must compare
  them directly.
- **Proxy promotion:** source retrieval and a clean PDF cannot pass. The pass
  object is a coherent empirical tuple and a defensible retain/narrow/reject
  verdict.
- **Stale evidence:** the corpus explicitly deferred three empirical monetary
  comparators. Writing before technically reading them would repeat the failure
  the corpus anticipated.
- **Identification mismatch:** recursive VAR and FAVAR innovations are
  model-dependent. They cannot be relabeled as modern external-instrument or
  high-frequency causal shocks.
- **Observable mismatch:** industrial production, producer prices, consumer
  prices, value added, gross output, payroll employment, wages, investment, and
  durable stocks are not interchangeable. Availability in separate datasets is
  not evidence of a matched estimand.
- **Mechanism overreach:** industry characteristics can explain descriptive
  heterogeneity without identifying nominal, network, or real structural
  contributions. The chapter must state the distinction.
- **Misleading success:** a long list of plausible data series could hide that
  sample, frequency, classification, vintage, and price concept do not align.
  The earliest diagnostic is an exact source-by-source object matrix.
- **Stop conditions:** stop only for inaccessible technical versions of all
  three deferred comparators or a real PI choice after the evidence verdict.
  Rejection of the monetary candidate is a scientific result, not a blocker.

Verdict: `PASS_AFTER_REVISION`. The original immediate-writing idea failed
because the empirical branch was knowingly incomplete. This revised plan adds
only the three predeclared, decision-changing technical readings and then moves
directly to the reader-facing decision.

## Execution

1. Capture tractable technical versions or precise access records for the three
   deferred empirical comparators.
2. Read their identification, data, industry construction, IRFs, characteristic
   regressions, robustness, and relevant appendices.
3. Compare their estimands with Ottonello--Winberry and the mechanism sources.
4. Write one standalone 8--12 page LaTeX decision chapter organized by the
   shock--observable--mechanism decision, not by paper.
5. Compile and inspect the PDF; run equation/source, typo/reference, interface,
   and seven-question cold-reader checks.
6. Record one consolidated result and a direct verdict relative to the fiscal
   recommendation.

## No-Build Boundary

No DSGE/Dynare authoring, benchmark selection, project derivation, calibration,
simulation, estimation, data download, concordance construction, or empirical
run is authorized. Small public scholarly PDFs and static source/code records
may be captured and inspected.

## Outputs

- `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_monetary_identification_observable_decision.tex`
- `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_monetary_identification_observable_decision.pdf`
- `docs/AIpostdoc/results/industry_dsge_monetary_identification_observable_subpass_result_2026_07_18.md`
