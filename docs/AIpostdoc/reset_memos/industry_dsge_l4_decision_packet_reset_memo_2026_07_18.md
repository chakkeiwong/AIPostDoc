# Industry DSGE L4 Decision Packet Reset Memo

Date: 2026-07-18

Status: `L4_COMPLETE_WITH_LIMITS_PI_RESEARCH_QUESTION_DECISION_REQUIRED_NO_BUILD`

## Mission State

The industry-DSGE literature program has completed L0--L4 to the bounded PI
decision standard. The three candidate evidence trees were expanded across
mechanism, empirical identification, treatment/data construction, and
code/access evidence. They are saturated for choosing a research question, not
exhaustive for every later benchmark or implementation decision.

The hard no-build gate remains active. No primary benchmark was selected; no
DSGE/Dynare model was authored; and no project derivation, calibration,
simulation, estimation, or source-code execution occurred.

## Canonical Human-Facing Reader Artifact

- TeX:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_reader_edition.tex`
- PDF:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_reader_edition.pdf`
- PDF length: 115 pages.
- TeX SHA-256:
  `9de8091b757c42df2f2fac81fa1f3d57a1420d34c5b70471349ee068d62bf084`.
- PDF SHA-256:
  `69ad260d2e104117e345dbd7bab166eb0316a6e4c03783f20bfe9edcdadf687b`.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error` passed.
- The final log has no warning, error, overfull/underfull box, undefined
  citation/reference, multiply-defined-label, or bookmark-level match.
- Every one of the original dossier's 6,257 TeX lines appears unchanged and in
  order in the reader edition.  The source delta is 600 insertions and zero
  deletions.
- The edition adds a running procurement story, six mechanism-led parts, 38
  source-to-source teaching bridges, eight story/part-question boxes, and five
  cumulative checkpoints while preserving all equations, source units,
  qualifications, L3/L4 synthesis, source boundaries, and nonclaims.
- All 115 pages rendered successfully.  Six bounded contact sheets and the
  prologue, all part boundaries, checkpoints, and representative bridge-to-
  equation transitions were inspected at readable resolution.
- Corrected result:
  `docs/AIpostdoc/results/industry_dsge_full_content_reader_edition_result_2026_07_18.md`.

## Frozen Technical Baseline

- TeX:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.tex`
- PDF:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.pdf`
- PDF length: 102 pages.
- TeX SHA-256:
  `f08e8ce3017e695b56171d78be80de1e6839a774b456399d1edd25608b51547b`.
- PDF SHA-256:
  `7444f6daf3c3f53ca11ec74789259d60e325f7896954788c295b67904054342b`.
- These hashes are unchanged by the full-content reader repair.
- The original dossier remains the frozen technical and provenance baseline.
  The full reader edition contains it in full and adds teaching material around
  it; the baseline remains useful for exact source comparison.
- The earlier readability result's `PASS_FOR_BOUNDED_OPENING_SLICE` remains
  historically accurate.  Its implicit whole-document readability hypothesis
  failed because the source-led architecture remained dominant.

## Optional Orientation Map And Retraction

- TeX:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_reader_synthesis.tex`
- PDF:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_reader_synthesis.pdf`
- PDF length: 21 pages.
- The file now labels itself explicitly as an orientation map, not the full
  reader edition.
- Its prior designation as the canonical human-facing L4 artifact is retracted.
  Fewer pages did not establish greater readability, and deletion of the
  technical content was the wrong repair objective.
- Historical result status:
  `RETRACTED_AS_CANONICAL_READER_ORIENTATION_MAP_ONLY` in
  `docs/AIpostdoc/results/industry_dsge_reader_synthesis_spine_rebuild_result_2026_07_18.md`.

## Scientific Decision

The recommended question is:

> How much of the recipient, upstream-supplier, and downstream-customer
> price--wage--quantity response to a common granular public-procurement demand
> treatment is explained by information timing, public-demand composition,
> recipient characteristics, relative-price adjustment, nominal rigidity, and
> labor mobility; and does any residual joint response require capacity or
> decreasing returns?

Candidate 2 is no longer a separate downstream mission. Procurement
information timing is a required empirical identification workstream inside
the recommended fiscal question. Capacity is the final residual margin, not
the presumed starting mechanism.

The retained alternative is the same-treatment comparison of precautionary
prices, directly observed inaction, and supplier rewiring after industry
uncertainty. It ranks lower because generic pricing, real-options, investment/
hiring, and fixed-network branches are occupied, while treatment equivalence,
proprietary data, latent action states, and link-data cost weaken feasibility.

## Candidate-Tree Closure

- Fiscal mechanism: granular incidence, aggregate composition, sector origin,
  nominal composition, relative prices, mobility, recipient growth, and fixed-
  price allocation are dispositioned.
- Information timing: public event clocks, structural-versus-Wold news, market
  information, maximum-FEVD rotation, and large-factor information are
  dispositioned.
- Uncertainty mechanism: public measurement, expected-versus-realized
  volatility, lumpy adjustment, real-options investment, fixed-network
  precautionary pricing, and endogenous links are dispositioned.

The manifest validates at 55 unique source IDs.

## Proebsting Boundary

Proebsting (2022), *Market Segmentation and Spending Multipliers*, DOI
`10.1016/j.jmoneco.2022.02.008`, was the final direct Candidate 1 source check.
Its exact identity and KU Leuven accepted-version endpoint were verified, but
repeated trusted retrieval failed during TLS negotiation. It was not
technically read. Its abstract is used only as a novelty warning: do not claim
that sluggish sector switching plus concentrated public demand is new.

If the recommended question is selected and labor segmentation remains a
claimed contribution, source recovery and technical reading are mandatory in
L5. This blocker does not prevent selecting the broader common-treatment
observable-vector question.

## PI Decision Required

Choose one:

1. select the recommended integrated fiscal question;
2. revise its treatment, outcome, mechanism, or scope;
3. select the uncertainty alternative; or
4. stop or defer.

If option 1 is selected, the next program is an L5 empirical-target/data-
feasibility freeze followed by canonical benchmark and foundation comparison.
It is not immediate model coding.

## Files Not Touched

The Audit-Replicate lane and `docs/AIpostdoc/mission_control_state.json` contain
other agents' live changes and were not edited in this completion pass.
