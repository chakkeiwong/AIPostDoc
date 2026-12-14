# Industry-DSGE Monetary Identification And Observable Subpass

Date: 2026-07-18

Status: `COMPLETE_NARROW_AND_DEFER_MONETARY_BRANCH_NO_BUILD`

## Scientific Question

Is the manual monetary-response candidate a viable competitor to the completed
L4 fiscal-procurement recommendation?

Candidate under test:

> After an identified monetary-policy disturbance, can industry prices,
> quantities, employment or wages, and investment distinguish nominal rigidity,
> production-network propagation, and real adjustment margins?

The comparison criterion was a coherent common tuple for shock, information set,
industry unit, outcome vector, frequency, sample, and mechanism comparison. This
was not a test of whether monetary heterogeneity exists.

## Work Completed

- Retrieved and hash-bound the three deferred empirical comparators:
  Dedola--Lippi, Peersman--Smets, and Boivin--Giannoni--Mihov.
- Retrieved and technically inspected the two closest modern neighbors:
  Ghassibe and Ozdagli--Weber.
- Recorded all five source units in the durable corpus manifest and one combined
  PI technical note:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/05_pi_reading_notes/monetary_empirical_comparators_pi_technical_reading.md`.
- Preserved version boundaries. Detailed claims use the inspected working-paper
  or thesis copies; later DOI records establish identity only. Final-version
  deltas for all five newly activated sources remain unchecked.
- Wrote the reader-facing decision chapter:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_monetary_identification_observable_decision.tex`.
- Compiled the canonical PDF at the same path with the `.pdf` suffix.

## Evidence Summary

The source ladder has a consistent pattern.

| Rung | Repair supplied | Object still missing |
| --- | --- | --- |
| Dedola--Lippi | broad manufacturing production responses and characteristic rankings | prices, labor, wages, investment, and a modern shock |
| Peersman--Smets | recession/boom state dependence and euro-area industry breadth | matched outcomes and a non-model-dependent shock |
| Boivin--Giannoni--Mihov | paired PCE price--quantity responses under a large information set | production-industry alignment, labor/investment, and an external shock |
| Ghassibe | detailed IO-bridged final-consumption dynamics and network counterfactual | production output, labor, wages, investment, confidence bands, and a common full vector |
| Ozdagli--Weber | high-frequency shock timing and network incidence with fundamentals checks | real production vector, prices, labor, wages, investment, and mechanism separation |
| Ottonello--Winberry | high-frequency firm-investment interaction | industry incidence and population bridge |

The sources cannot be spliced because the shocks, units, outcomes, and mechanism
variables differ. A PCE category is not automatically a production industry; a
PPI is not a matched production quantity; a stock return is not output; a
within-firm investment slope with sector-time fixed effects is not an industry
investment response. Cross-sectional characteristics nominate mechanisms but do
not allocate causal shares without additional identifying structure.

## Decision

`NARROW_AND_DEFER_MONETARY_BRANCH_FISCAL_RECOMMENDATION_REMAINS_INCUMBENT`

The full monetary candidate fails its primary retention criterion. No inspected
source, or defensible union of sources, supplies a common modern monetary shock
with aligned industry price, production, labor/wage, and investment objects and
a defensible three-way nominal/network/real decomposition.

This is candidate rejection, not research-direction rejection. The evidence
supports three narrower facts: heterogeneous industry output and consumption
responses; network propagation in final consumption, market valuation, and later
fundamentals; and firm-level investment heterogeneity by financial position.

The surviving monetary question is narrower:

> Can one modern monetary disturbance identify a matched production-industry
> output--employment response, and can one predeclared predetermined exposure
> explain a falsifiable part of its timing or magnitude?

That question is deferred pending a separate data-feasibility and novelty pass.
It does not select a DSGE benchmark and does not authorize model construction.

## Skeptical Plan Audit And Evidence Contract

| Item | Verdict |
| --- | --- |
| Wrong baseline | Avoided: the completed fiscal L4 recommendation remained the comparator; the monetary pilot was only a candidate. |
| Proxy promotion | Avoided: source counts, clean compilation, and page count were diagnostics only. The pass object was a coherent empirical tuple. |
| Stale evidence | Repaired: all three explicitly deferred empirical comparators were technically read before writing. |
| Identification mismatch | Preserved: recursive VAR/FAVAR innovations were not relabeled as external instruments or high-frequency causal shocks. |
| Observable mismatch | Exposed in the source matrix and reader-facing table; no concordance was built under the no-build gate. |
| Mechanism overreach | Vetoed: no additive causal shares were inferred from correlated characteristics or separate samples. |
| Stop condition | Scientific narrowing fired; no true blocker was encountered. |

## Readability And Human Interface Audit

The chapter is organized by an estimand ladder, not by paper order. Each rung
answers: what puzzle did the source repair, and what did that repair give up?
The first page states the decision; the response-vector equation defines the
target; the observable matrix makes the missing common object visible; the
surviving-question box narrows the research frontier; and the final table compares
the monetary branch directly with the fiscal incumbent.

### Cold-reader questions

1. **What is the puzzle?** Industry responses differ, but that dispersion does
   not by itself identify a mechanism.
2. **Why is a paper sequence insufficient?** Each source uses a different shock,
   unit, or outcome, so the apparent vector changes estimands when assembled.
3. **What is the key mathematical object?** Equation (1) defines the proposed
   same-shock production-unit response vector; equation (2) states the desired
   mechanism map; the Ghassibe display is a compact source-anchored empirical
   network equation.
4. **What assumptions matter?** Shock information and timing, industry versus
   category definitions, producer versus consumer prices, network orientation,
   and the maintained structure needed to interpret mechanism exposures.
5. **What does the evidence establish?** Heterogeneous responses and network or
   financial margins in their source-specific designs, not one common vector.
6. **What remains unknown?** Whether a modern shock can support a matched
   production-industry output--employment design.
7. **What decision is requested?** Keep the fiscal L4 recommendation incumbent;
   defer monetary work to a bounded feasibility question.

## Four-Ledger Close

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | `pass_for_bounded_decision_chapter`: the rendered chapter teaches the shock--unit--outcome mismatch and ends with a direct PI verdict. |
| Mathematical integrity | Three displayed objects were checked for role, notation, and equality status. The response vector and mechanism map are explicitly proposed disciplines; the Ghassibe equation is labeled a compact restatement of precursor equation (45), not a new derivation. No model equation was asserted as locally derived. |
| Source fidelity | `pass_with_version_limits`: source results, cross-source inferences, and open questions are separated; final-publication equivalence remains unclaimed for the five newly activated precursors. |
| Typography and rendering | `pass_for_inspected_12_page_pdf`: all pages rendered; title, contents, equations, both tables, decision boxes, page breaks, and references inspected. No clipping or overflow observed. |

## Deterministic Verification

- Command: `latexmk -pdf -interaction=nonstopmode -halt-on-error industry_dsge_monetary_identification_observable_decision.tex`
- Result: passed; 12-page PDF produced.
- Surface audit: 659 TeX lines, 4,143 rough words, 15 headings, 3 equations, 5
  labels, 0 duplicate labels, 0 missing references, 0 unlabeled displays, 0
  repeated-word candidates, 0 placeholder candidates.
- LaTeX log: no undefined citations/references, overfull/underfull boxes, or
  errors after the final pass.
- Render command: `render_review_pages.sh ... 1 12`; all 12 pages rendered.
- Corpus manifest: JSONL parse completed successfully after the five source-row
  updates.
- Final TeX SHA-256: `13881bf88079eb6a502f755e7adc60453c8dde6b1f17b20a873c3bc19981c2c4`.
- Final PDF SHA-256: `f3e8f26d9bb842ddbeb935fdc8e911da763866846868913e5e3a2ee0c3ca3beb`.

### Build manifest

| Field | Value |
| --- | --- |
| Git commit | `8501da0fa1e233101f547ceffeade82705e2c7dd` |
| Command | `latexmk -pdf -interaction=nonstopmode -halt-on-error industry_dsge_monetary_identification_observable_decision.tex` |
| Environment | host TinyTeX / pdfTeX 1.40.29; no conda environment required |
| CPU/GPU | CPU document build; GPU not applicable |
| Source/data version | five hash-bound paper versions recorded in the combined reading note and corpus manifest; no dataset constructed |
| Random seeds | N/A; deterministic document build |
| Wall time | final compile approximately 1.2 seconds; source retrieval/reading not timed as an experiment |
| Plan | `docs/plans/industry_dsge_monetary_identification_observable_subpass_2026_07_18.md` |
| Outputs | canonical TeX/PDF, combined source note, corpus manifest rows, and this result note |

## Non-Claims And Next Frontier

This result does not claim a selected monetary benchmark, data readiness,
novelty, causal mechanism ranking, DSGE correctness, calibration readiness, or
replication of any reported estimate. No code, model, data panel, concordance,
VAR, FAVAR, event study, spatial regression, calibration, simulation, or
estimation was executed.

The next action is the PI decision on the incumbent fiscal-procurement question.
If selected, proceed to the planned L5 empirical-target/data-feasibility freeze
and then foundation comparison. Do not resume a monetary suffix ladder or build
a DSGE model from this subpass without a new explicit scope decision.
