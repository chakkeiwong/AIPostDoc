# Industry-DSGE Manual Epistemic Authoring Pilot

Date: 2026-07-18

## Verdict

`successful_manual_authoring_pilot_with_limits`

The pilot supports the authoring hypothesis that a literature dossier becomes
more useful when a bounded source set is rewritten as a causal argument with
explicit mechanism transitions, source boundaries, equations in context, and a
research decision at the end. It does not establish that the full literature
survey is complete, that the proposed monetary-shock design is identified, or
that a DSGE benchmark should now be built.

This is a scientific and reader-facing result, not a new governance,
controller, runtime, schema, milestone, product-readiness, or security result.

## Scientific Delta

The original 102-page dossier remains the evidence-rich corpus. This pilot adds
a separate 11-page chapter that changes the reader's question from:

```text
Which papers discuss heterogeneous industries?
```

to:

```text
After a monetary-policy disturbance, when can heterogeneous industry responses
be attributed to nominal rigidity, network propagation, or real adjustment
frictions?
```

The argument now has a necessity chain:

```text
common movement is not a common shock
-> a multisector monetary model supplies candidate mechanisms
-> state-dependent pricing changes magnitudes and signs
-> durability supplies a sign veto
-> rigidity and network position interact
-> the network changes the policy-relevant price object
-> labor mobility changes the relative-price estimand
-> quantity responses alone do not classify supply and demand
-> an identified shock plus nested mechanism decomposition is the next frontier
```

The resulting research frontier is narrower than ``build a multisector DSGE``:

1. identify a monetary disturbance and its information set;
2. define the industry and observable objects, including gross output versus
   value added and durable purchases versus stocks;
3. construct nested comparators from representative nominal adjustment through
   heterogeneous rigidity, networks, and then labor/durable margins; and
4. use industry prices, quantities, employment or hours, wages, investment, and
   network-adjusted exposure jointly rather than treating output as a shock
   classifier.

The chapter deliberately stops before benchmark selection, calibration,
simulation, estimation, or model authoring.

## Reader Comprehension Ledger

The rendered chapter was tested against the seven questions in the plan.

| Cold-reader question | Answer available from the chapter | Status |
| --- | --- | --- |
| Why do heterogeneous responses contain information? | They retain relative prices, factor movements, supplier exposures, timing, and signs that aggregation can hide; heterogeneity is useful only when tied to an identified disturbance and transmission mechanism. | answered |
| Why do networks not identify the shock? | A sector shock can propagate through supplier-user links and create common movement, so covariance or centrality mixes primitive shocks with equilibrium propagation. | answered |
| What is the nominal-rigidity mechanism? | Price or wage rigidity changes how industries absorb demand disturbances through quantities and marginal-cost wedges; state-dependent selection and input costs determine the response, so mean frequency is not enough. | answered |
| What is the durable sign veto? | In the source's polar flexible-price, mobile-factor benchmark, durable output can move with the wrong sign; matching aggregate moments does not repair that contradiction. | answered |
| How do network and rigidity interact? | Rigidity changes effective network centrality: a physically central supplier need not be central for nominal transmission, so additive centrality and rigidity coefficients are not automatically causal. | answered |
| Why do labor mobility and supply/demand evidence matter? | Mobility changes the relative-wage and relative-price response to asymmetric reallocation; output declines alone do not identify supply versus demand, so prices, slack, employment, wages, and network exposure are needed jointly. | answered |
| What is the final research frontier? | An identified monetary-shock response vector with nested nominal, network, labor-mobility, and durability comparators, subject to an identification subpass before construction. | answered |

The chapter is not a replacement for the dossier. A reader who needs the full
source inventory, access limitations, equation ledger, or code-status evidence
must still use the original corpus and its sidecars.

## Mathematical And Source Integrity Ledger

- The Cantelmo--Melina relative-price display follows source equation (27) in
  the technically read November 2020 arXiv version. Its coefficients are
  explicitly renamed locally as `varpi_1` and `varpi_2`; this is a notational
  change, not a new derivation or empirical equation. A final source comparison
  caught and corrected an initial transcription that had swapped the two source
  coefficient definitions before this result was closed.
- The source assumptions are stated where they matter: equal nominal
  parameters for the relative-price display, source-specific mobile-labor or
  flexible-price environments, durability as a stock-flow distinction, and the
  equilibrium contract behind the Baqaee--Farhi supply/demand signs.
- The Rubbo vector Phillips display is labeled a source-grounded compact summary,
  not a claim that every source shares its notation or timing.
- FSW's structural aggregate shock is explicitly distinguished from an
  identified monetary shock. BCRM, PSW, Rubbo, and Cantelmo--Melina model
  experiments are not presented as identified industry monetary impulse
  responses.
- Source results, local cross-paper synthesis, and unresolved empirical
  questions are separated in the prose and in the closing source-boundary
  section.
- Working-paper and final-version boundaries remain visible. In particular,
  the final Barsky--House--Kimball equations and the final Cantelmo--Melina
  article were not technically inspected; the chapter uses the local technical
  versions named in its references.
- No code, model, calibration, simulation, estimation, or benchmark selection
  was executed. Consequently, executable alignment and scientific correctness
  remain unclaimed.

## Typography And Rendering Ledger

The reader-facing artifact is:

`docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_monetary_mechanism_argument_pilot.tex`

Compiled PDF:

`docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_monetary_mechanism_argument_pilot.pdf`

Checks performed:

- `latexmk -pdf -interaction=nonstopmode -halt-on-error` completed in the
  synthesis directory and stabilized after the reference pass.
- The PDF has 11 pages. The first page, equation pages, synthesis table,
  research-frontier/PI-decision page, and references were rendered and
  inspected at readable resolution.
- The surface audit reports 9 displayed equations, 9 labels, 9 references, no
  duplicate labels, no missing reference targets, no unlabeled displays, and no
  repeated-word or placeholder candidates.
- The final LaTeX log has no overfull or underfull box, undefined citation,
  missing reference, or duplicate-label warning. The remaining
  `rerunfilecheck` package line is informational.
- The Cantelmo--Melina equation was split with `aligned` after the first render
  exposed a horizontal overflow. The final render is unclipped.

## Baseline Preservation

The original dossier was not edited or replaced.

| Artifact | Pages | SHA-256 |
| --- | ---: | --- |
| `industry_dsge_literature_dossier.tex` | source | `f08e8ce3017e695b56171d78be80de1e6839a774b456399d1edd25608b51547b` |
| `industry_dsge_literature_dossier.pdf` | 102 | `7444f6daf3c3f53ca11ec74789259d60e325f7896954788c295b67904054342b` |

The pilot artifact hashes after the final build are:

| Artifact | Pages | SHA-256 |
| --- | ---: | --- |
| `industry_dsge_monetary_mechanism_argument_pilot.tex` | source | `d638d363d8ee8a08d8066cf807df611414c708b0cd5f4ff5042cd8425d91574e` |
| `industry_dsge_monetary_mechanism_argument_pilot.pdf` | 11 | `fae625a05833c4085213169ebcc6699689ae36a3ba90a00f162302bf0c298200` |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit inspected | `8501da0fa1e233101f547ceffeade82705e2c7dd` |
| Environment | Python 3.11.15; TeX Live/TinyTeX 2026; `latexmk` 4.88 |
| Build command | `latexmk -pdf -interaction=nonstopmode -halt-on-error industry_dsge_monetary_mechanism_argument_pilot.tex` |
| Surface audit | `scholarly_surface_audit.py` with final TeX and PDF paths |
| Render audit | `render_review_pages.sh ... 1 11` |
| Random seeds | `N/A`: no stochastic run |
| GPU/CPU status | `N/A`: no numerical execution |
| Wall time | short local document build and inspection; no long run |
| Plan | `docs/plans/industry_dsge_manual_epistemic_authoring_pilot_2026_07_18.md` |
| Result | this file |

## Decision Table

| Ledger/decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Scientific synthesis | Mechanisms are ordered into a narrower, testable research design | No source-boundary or shock-transfer veto fired; construction gate remains active | monetary-shock identification and defensible observable contract | perform the identification-and-observable subpass | no causal ranking or model choice |
| Reader comprehension | Seven cold-reader questions answerable from the rendered chapter | No missing bridge found in the bounded chapter | full 102-page dossier still needs a separate reading route | use this chapter as the spine for later dossier navigation, without deleting content | whole-dossier readability |
| Mathematical/source integrity | Central displays have source roles, assumptions, notation, and limits | CM notation ambiguity and equation overflow repaired | final-version/code gaps remain | keep source-grounded technical reading active where the frontier depends on it | mathematical correctness of every corpus equation |
| Typography/rendering | No clipping, overflow, missing references, or placeholder defects | No rendering veto | ordinary human taste and later reader feedback are untested | obtain human reaction or transfer the authoring loop to one bounded BGS chapter | publication quality or universal readability |

## Next Action

Remain under the live no-build gate. The next scientific unit is an
identification-and-observable subpass covering candidate monetary shocks,
industry definitions, price/output accounting, and the response vector needed
to discriminate nominal, network, and real mechanisms. It should produce a
source-grounded decision packet before any model construction.

Do not respond to this pilot by creating another controller, skill, schema,
security layer, milestone ladder, or document-shortening pass. A later skill or
runtime is justified only if a second bounded writing transfer demonstrates that
the manual authoring loop itself is repeatable and the missing work is truly
mechanical rather than conceptual.
