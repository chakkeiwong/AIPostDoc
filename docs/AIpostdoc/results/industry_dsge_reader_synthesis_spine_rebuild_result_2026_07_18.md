# Industry-DSGE Reader Synthesis Spine-Rebuild Result

Date: 2026-07-18

Status: `RETRACTED_AS_CANONICAL_READER_ORIENTATION_MAP_ONLY`

> **Retraction (2026-07-18).** The scientific summary below remains a usable
> orientation map, but its promotion as the canonical readable artifact was
> wrong.  It deleted technical content relative to the 102-page dossier and
> treated compression as readability.  It cannot certify whole-program
> readability.  The corrected full-content reader edition preserves every
> original TeX line and adds narrative, teaching bridges, and synthesis
> checkpoints throughout.  See
> `docs/AIpostdoc/results/industry_dsge_full_content_reader_edition_result_2026_07_18.md`.

## Outcome

The earlier readability intervention improved the entrance to the 102-page
industry-DSGE dossier but did not repair its paper-by-paper architecture.  That
whole-document readability hypothesis is now rejected.  This program created a
separate 21-page LaTeX/PDF reader synthesis organized by one causal and
decision spine:

```text
procurement information
-> network exposure
-> price, wage, factor, and dynamic translation
-> observed response and accounting
-> common-treatment mechanism ladder
-> PI research-question decision
```

Sources now appear inside that argument as evidence, qualifications, and
falsifiers.  They organize only the compact evidence-map appendix.  The
original dossier remains unchanged as the technical source/evidence companion.

## Artifacts

- Plan:
  `docs/plans/industry_dsge_reader_synthesis_spine_rebuild_program_2026_07_18.md`
- Canonical human-facing TeX:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_reader_synthesis.tex`
- Canonical human-facing PDF:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_reader_synthesis.pdf`
- Technical source/evidence companion:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.tex`
- Reset memo:
  `docs/AIpostdoc/reset_memos/industry_dsge_l4_decision_packet_reset_memo_2026_07_18.md`

## Scientific Delta

No scientific ranking, source set, benchmark, or claim boundary changed.  The
reader-facing delta is architectural and explanatory:

- starts with the recipient--supplier--customer sign puzzle;
- defines a joint price--wage--quantity response vector rather than selecting
  one favorable multiplier;
- separates network connection from behavioral propagation;
- teaches five analytical joints: information, exposure, prices/factors,
  dynamics, and measurement;
- states cross-family findings before model disagreements;
- converts disagreements into observable discrimination obligations;
- organizes fiscal evidence as a four-link chain and six-rung common-treatment
  comparator ladder;
- places procurement timing inside the fiscal identification problem;
- presents the uncertainty branch as the strongest same-treatment alternative;
- ends with the exact PI choice, falsifiers, next frontier, and no-build gate;
- moves source roles and version/access qualifications to compact appendices.

The scientific recommendation remains:

> How much of the recipient, upstream-supplier, and downstream-customer
> price--wage--quantity response to a common granular public-procurement demand
> treatment is explained by information timing, public-demand composition,
> recipient characteristics, relative-price adjustment, nominal rigidity, and
> labor mobility; and does any residual joint response require capacity or
> decreasing returns?

This question remains recommended, not selected.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `8501da0fa1e233101f547ceffeade82705e2c7dd` |
| Branch | `main` |
| Python | 3.11.15 |
| LaTeX | `latexmk` 4.88, pdfTeX 1.40.29, TeX Live 2026 |
| MathDevMCP | `/home/chakwong/python/MathDevMCP`, focused audit through `mathdevmcp.cli` |
| GPU | N/A; no GPU action |
| Data | N/A; no data, code, model, regression, or source package executed |
| Random seeds | N/A; deterministic document diagnostics only |
| Final timestamp | `2026-07-18T04:31:06+08:00` |
| TeX SHA-256 | `cd7833bba5c328b204a7dd2f2f1f94a671d2542d83aeb6cfba38a23f9dca22ed` |
| PDF SHA-256 | `0b7939b365ae0fa8a0acde3117874717a057f420dd1300b803e66e8447e125c3` |
| Technical-dossier TeX SHA-256 | `f08e8ce3017e695b56171d78be80de1e6839a774b456399d1edd25608b51547b` |
| Technical-dossier PDF SHA-256 | `7444f6daf3c3f53ca11ec74789259d60e325f7896954788c295b67904054342b` |
| Surface audit | `/tmp/industry_dsge_reader_surface_final.md` and `.json` |
| Math audit | `/tmp/industry_dsge_reader_math_audit.md` and `.json` |
| Full rendered review | `/tmp/industry_dsge_reader_render/` and `/tmp/industry_dsge_reader_render_final/` |

## Verification

### Build And Surface

`latexmk -pdf -interaction=nonstopmode -halt-on-error` completed.  The final log
contains no warning, error, overfull/underfull box, undefined citation/reference,
or multiply-defined-label match.

The surface audit reports:

| Diagnostic | Final value |
| --- | ---: |
| PDF pages | 21 |
| Extracted PDF words | 8,146 |
| TeX lines | 1,210 |
| Rough TeX words | 7,536 |
| Sections / subsections | 14 / 22 |
| Equation environments | 3 |
| Labeled equations | 3 |
| Labels / references | 7 / 7 |
| Figures | 1 |
| Abstract words | 210 |
| Missing references | 0 |
| Duplicate labels | 0 |
| Unlabeled equations | 0 |
| Unreferenced labels | 0 |
| Long-sentence candidates | 0 |
| Repeated-word / placeholder candidates | 0 / 0 |

These diagnostics do not by themselves establish readability.

### Rendered Review

All 21 pages were rendered and inspected as a contact sheet.  The title page,
causal-spine figure, model-choice table, fiscal ladder, timing section, PI
decision, source-role appendix, version boundary, and bibliography were also
inspected at readable resolution.  No clipping, unreadable equation, truncated
table, broken hierarchy, orphaned qualifier, or navigation defect was found.

### Focused Mathematical Review

The three displays were checked by role:

| Display | Claimed target | Quantity actually written | Human verdict |
| --- | --- | --- | --- |
| `eq:response-vector` | Define the joint reader target | A nine-element local vector of recipient/upstream/downstream quantity, price, and wage responses | Correct as a local definition; explicitly not claimed as a common existing estimate |
| `eq:leontief-reader` | Explain accounting path exposure | Neumann series for a nonnegative `J x J` matrix under `rho(Omega) < 1` | Correct under the stated spectral-radius condition; not a behavioral IRF or welfare object |
| `eq:comparator-distance` | Expose the common-treatment comparison discipline | A positive-semidefinite weighted discrepancy schematic | Correct as a local design schematic; explicitly not an estimator or minimum-distance commitment |

MathDevMCP localized all 3 of 3 displays but returned 7 diagnostic abstentions,
7 proposals, 0 concrete repairs, and no certification.  Its only apparently
concrete concern was invertibility at the Leontief display.  The immediately
preceding prose already states `rho(Omega) < 1`, which implies `I-Omega` is
invertible and the Neumann series converges.  The finding is classified as a
localization/formalization false positive.  The definitions and matrix notation
were not encodable by the conservative SymPy route.  No MathDev output was
treated as proof or copied into the document.

## Cold-Reader Test

The nine program questions can be answered from the reader PDF without opening
the technical dossier:

1. **Puzzle:** procurement can expand recipients and upstream suppliers while
   contracting downstream customers after supplier prices and wages rise.
2. **Why the network is insufficient:** the network locates exposure, while
   information, prices, factors, adjustment, and measurement determine signs
   and incidence.
3. **Mechanism ladder:** information clock -> exposure -> equilibrium
   translation -> dynamic path -> measured outcome, followed by nested fiscal
   comparators.
4. **Robust findings:** indirect exposure matters; prices/factors and timing are
   essential; aggregate fit cannot validate industry structure; treatment,
   model, and measurement must align.
5. **Disagreements:** shock date, network object, price regime, mobility,
   capital/durability, non-convex adjustment, slack/scarcity, aggregation, and
   comparator class can change the answer.
6. **Why fiscal ranks first:** it supplies the sharpest observable sign puzzle,
   the closest common treatment, public-data feasibility, and a falsifiable
   comparator ladder.
7. **Why timing is a gate:** opportunity, award, obligation, constructed
   outflow, delivery, and payment are different clocks, and anticipation changes
   mechanism interpretation.
8. **Why uncertainty ranks lower:** its same-treatment price/action/link test is
   important but faces proprietary treatment data, latent action states,
   first-moment contamination, and costly link measurement.
9. **Decision:** select, revise, or reject the recommended fiscal question;
   select the uncertainty alternative; or stop/defer.  No build begins before
   that choice and the subsequent foundation gates.

Verdict: `PASS_FOR_MECHANISM_LED_READER_SURFACE_WITH_SOURCE_COMPANION`.

## Four-Ledger Decision Table

| Ledger | Decision | Primary criterion | Veto status | Main limit | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Reader comprehension | Historical pass as an orientation surface only; retracted for whole-program readability | Nine summary questions are answerable from the 21-page PDF, but the full technical content is absent | Full-content preservation veto fired after user review | No independent human-reader study; not a complete literature artifact | Whole-program readability or canonical-reader status |
| Mathematical integrity | Pass with explicit limits | Three displays have defined roles, symbols, assumptions, and equality status | No wrong-equation defect found; MathDev supplied no certifying backend evidence | No formal proof or source-wide equation audit | Document proof or model correctness |
| Source fidelity | Pass | Ranking and claims match the accepted L4 synthesis; source roles and access limits are retained | No new source, promoted result, or erased material blocker found | Reader citations are compact; exact anchors remain in the technical companion | Exhaustive coverage, novelty, or causal validity |
| Typography/rendering | Pass | Full PDF and key pages visually inspected; final build diagnostics are clean | No clipping, hierarchy, table, reference, or navigation veto found | PDF is untagged and no accessibility/user study was conducted | Accessibility or production publication readiness |

## Post-Run Red Team

The strongest alternative explanation is that the new document only feels more
coherent because it is shorter.  Page count cannot reject that explanation.
The substantive counterevidence is architectural: section units are now a
causal chain, robust findings, decision-relevant disagreements, a fiscal
evidence chain, a common-treatment ladder, timing falsifiers, an alternative,
and a PI choice.  Paper names no longer determine the body sequence.

The weakest evidence remains human comprehension.  The cold-reader test was
performed by the authoring agent against prespecified questions, not by an
independent macroeconomist.  A human reader who cannot explain the causal spine
or distinguish timing from mechanism would overturn the reader-comprehension
pass and trigger a same-document repair.

The main source-fidelity risk is compression: lower-level version, equation,
and access qualifications do not all appear in the 21-page surface.  That is
why the unchanged technical dossier remains canonical for provenance and why
the reader synthesis explicitly points to it.  The reader artifact must never
be used to claim that those source checks disappeared.

## Superseded Decision And Next Action

The former decision to promote this synthesis as the canonical human-facing L4
artifact is retracted.  The 21-page PDF is an optional orientation map only.
The canonical reader is the 115-page full-content reader edition, which
preserves the complete original dossier and adds the teaching layer throughout.

The scientific action remains the PI research-question decision.  Until that
decision, no L5 benchmark choice, foundation build, derivation, Dynare
authoring, calibration, simulation, or estimation is authorized.
