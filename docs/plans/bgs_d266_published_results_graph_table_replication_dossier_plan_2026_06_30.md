# BGS D266 Published Results Graph/Table Replication Dossier Plan

Date: 2026-06-30

## Objective

Create a committee-submission blocker and execution plan for reproducing the
published RES paper's graphs, tables, and key quantitative claims from the
official published paper and online appendix.

## Starting Status

D140 reproduced the three headline LSAP counterfactual numbers from the public
author output path:

- annual inflation effect: `-0.89652922667113`;
- investment effect: `7.944702638945252`;
- consumption effect: `-1.1551950065782763`.

D140 did not reproduce the published figures. The author-code dependency table
explicitly records `counterfactuals.py` plotting PDFs as `intentionally_skipped`
because the D140 target was numeric headline preflight.

Therefore current status is:

```text
headline_numeric_author_output_replication_yes
published_graph_replication_no
full_published_results_dossier_missing
```

## Skeptical Plan Audit

Risk checked before execution:

- Wrong baseline: use the official RES main paper and official online appendix
  supplied by the PI, not older working-paper copies or informal notes.
- Proxy metric drift: D140 numeric headline replication does not certify
  published graph replication, figure matching, posterior regeneration, or
  structural OBC validation.
- Missing scope: main-paper figures/tables and appendix figures/tables must be
  inventoried before any "published results replicated" claim.
- Hidden artifact risk: graph files must be generated and compared visually or
  numerically; a TSV of headline values is not a graph replication.
- Fair comparison risk: author-output replay, fresh independent regeneration,
  Dynare bridge, and final structural replication are separate claim classes.
- Stop condition: until every required figure/table/key claim has a status row,
  the committee report must carry a published-results replication blocker.

Audit result: proceed with blocker/inventory creation and report patch. Do not
claim the figures are replicated.

## Evidence Contract

Scientific question: Do we have a complete replication of the published RES
paper's graphs, tables, and key quantitative results?

Current baseline: D176 plus D140/D199/D200/D236 evidence.

Primary pass criterion for the eventual dossier:

- every official main-paper figure and table has a row;
- every official appendix figure and table that supports a substantive claim has
  a row;
- every row states source location, required author/local code path, required
  input files, generated artifact path, comparison method, comparison result,
  claim status, and nonclaims;
- graph rows include regenerated graph/PDF/PNG or a precise blocker;
- table/key-number rows include numeric comparison with tolerance;
- no row treats stored-output replay as independent structural validation.

Veto diagnostics:

- any official published figure/table/key result is missing from the inventory;
- any graph is called replicated without a generated graph artifact;
- any headline/result is called structurally validated while exact-OBC or
  accepted-approximation gates remain open;
- any published-paper-error accusation is made from graph mismatch before ruling
  out source/code/input/sample/plotting differences.

Explanatory diagnostics: D140 headline numbers, D199 fresh headline-style
quantity mismatch, D200 headline-date OBC overlap, D236 claim ladder, official
paper/appendix figure and table inventory.

Nonclaims: This plan does not close graph replication, full paper replication,
exact OBC validation, synthetic validation, or final code gates.

Artifacts:

- plan: `docs/plans/bgs_d266_published_results_graph_table_replication_dossier_plan_2026_06_30.md`
- future dossier directory:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/`

## Official Published Results Inventory

### Main RES Paper

Source: `docs/A Structural Investigation of Quantitative Easing RES Boehl(24).pdf`

Status: official 17-page published main paper inspected by text extraction.

| source item | published object | current local status |
| --- | --- | --- |
| Figure 1 | unconventional monetary policy measures: Fed balance sheet expansion | not replicated as graph |
| Table 1 | baseline real-economy parameter estimates | not fully replicated as published table |
| Table 2 | baseline financial-sector and QE parameter estimates | not fully replicated as published table |
| Figure 2 | counterfactual simulations without balance-sheet policies and cumulative net effects | D140 reproduces selected headline numbers only; graph not replicated |
| Figure 3 | counterfactual simulations without balance-sheet policies and cumulative net effects | graph not replicated |
| Figure 4 | IRFs to private security purchase shock | graph not replicated |
| Figure 5 | IRFs to capital security purchase shock for different `sigma_c` | graph not replicated |

Main-text quantitative claims needing row-level comparison include at least:

- inflation falls by about `0.9` annually under all LSAPs;
- investment rises by nearly `8`;
- consumption falls by about `1.2`;
- private securities/MBS and Treasury purchase effects on spreads and output;
- CBL effect on credit spread and negligible output effect;
- IRF qualitative sign and credible-set statements in Figures 4--5.

### Official Online Appendix

Source: `docs/A Structural Investigation of Quantitative Easing RES Appendix Boehl(24).pdf`

Status: official 60-page online appendix inspected by text extraction.

| source item | published object | current local status |
| --- | --- | --- |
| Table D.1 | baseline exogenous shock-process estimates | not fully replicated |
| Figure E.1 | IRFs to central-bank liquidity provision shock | not replicated |
| Figure E.2 | IRFs to government-bond purchase shock | not replicated |
| Figure E.3 | IRFs to monetary policy shock | not replicated |
| Figure F.4 | historical shock decomposition, baseline model | not replicated |
| Figure F.5 | historical shock decomposition, baseline model | not replicated |
| Figure G.6 | expected ZLB durations and distributions | not replicated |
| Figure H.7 | conventional policy shock versus capital-security purchases | not replicated |
| Figure H.8 | conventional policy shock versus government-bond purchases | not replicated |
| Table I.2 | endogenous-QE parameter estimates | not replicated |
| Table I.3 | endogenous-QE parameter estimates, continued | not replicated |
| Figure I.9 | endogenous-QE counterfactual simulations | not replicated |
| Figure I.10 | historical decomposition of endogenous asset purchases | not replicated |
| Figure J.11 | pre-crisis-sample IRFs to private security purchases | not replicated |
| Figure J.12 | pre-crisis-sample IRFs to government-bond purchases | not replicated |
| Table J.4 | pre-crisis parameter estimates | not replicated |
| Table J.5 | pre-crisis parameter estimates, continued | not replicated |
| Table K.6 | extended-sample parameter estimates | not replicated |
| Table K.7 | extended-sample parameter estimates, continued | not replicated |
| Figure K.13 | extended-sample counterfactual simulations | not replicated |
| Figure K.14 | extended-sample IRFs to private security purchases | not replicated |
| Figure K.15 | extended-sample IRFs to government-bond purchases | not replicated |
| Table L.8 | borrowing/lending-household posterior estimates | not replicated |
| Figure L.16 | borrowing-household counterfactual simulations | not replicated |
| Figure L.17 | borrowing-household counterfactual simulations | not replicated |
| Figures N.18--N.24 | DE-MCMC traceplots for selected baseline parameters | not replicated |

## Execution Subplan

1. Create the D266 dossier directory with an inventory CSV/TSV.
2. For each main-paper figure/table/key claim, map the official source item to
   the relevant author script, stored output file, local reconstruction script,
   or blocker.
3. Prioritize main-paper Figure 2/Figure 3 and Tables 1--2, because they carry
   the principal committee claims.
4. Regenerate graph artifacts where author outputs and plotting code are
   available, preserving the generated PDF/PNG and comparison note.
5. For every table, extract published values and compare against author-output
   or local posterior summaries with explicit tolerance. Exact reproduction of
   the public author `mcmc_summary()` table requires `bgs_final0_sampler.h5`;
   if that large sampler file is unavailable, compare the official table values
   to the 2,000 stored parameter draws in `bgs_final0_res.npz` and label the
   result as stored-draw comparison, not exact table regeneration.
6. For every graph, compare either plotted data arrays or image/visual features;
   if only numeric arrays are available, label the row as numeric-only, not graph
   replicated.
7. Integrate the accepted dossier results into the committee report only after
   the generated artifacts and comparison notes exist.

## D266 Execution Update 2026-06-30

Skeptical audit after source-code inspection:

- `counterfactuals.py` is sufficient to regenerate the main counterfactual
  figure pair from `bgs_final0_meta.npz` and `bgs_final0_res.npz`, with local
  compatibility shims for the historical pydsge/grgrlib environment.
- `estimation_summary.py` calls `mod0.mcmc_summary()`, which requires
  `output/bgs_final0_sampler.h5`. That large file is not present in the current
  D140 output package. Therefore Tables 1--2 cannot be called exactly
  regenerated by the author summary path unless the sampler file is retrieved or
  otherwise supplied.
- The stored result dictionary does contain `pars` with shape `(2000, 66)` and
  the model object exposes the corresponding 66 parameter names. This supports a
  narrower Tables 1--2 stored-draw comparison branch.

Execution contract for the first D266 runtime:

- regenerate Figure 1 from the local author data witness and `fed_bs_data.py`
  plotting semantics;
- regenerate the Figure 2/Figure 3 counterfactual panel pair from the author
  `counterfactuals.py` semantics and stored author outputs;
- write plotted-array summaries and hash manifests;
- write a Tables 1--2 stored-draw comparison table, clearly labeled as not an
  exact `mcmc_summary()` regeneration;
- keep `published_results_graph_table_replication_dossier_missing` open for
  official appendix figures/tables and for any main-paper object still lacking
  exact comparison evidence.

## Chapter Integration Evidence Contract 2026-06-30

Objective: integrate the executed D266 evidence into the D176 committee
monograph as a reader-facing chapter on replication results, not as a
governance artifact list.

Skeptical audit before editing:

- Wrong baseline risk: the chapter must refer to the official RES main paper
  and official online appendix as source anchors, and must not treat older
  working papers or local D-number packets as the reader's baseline.
- Proxy metric risk: author-path graph regeneration, headline numeric replay,
  and stored-draw table comparison are useful evidence classes, but none is
  full independent structural replication.
- Missing scope risk: Figures 4--5, the appendix figures/tables, traceplots,
  and exact sampler-backed Tables 1--2 remain open and must stay visible.
- Artifact-list risk: the chapter must explain what the evidence means for a
  human reader rather than listing file paths as the main argument.
- Overclaim risk: the Table 2 portfolio-adjustment-cost interval issue is an
  internal rendered-table consistency issue, not by itself a paper-level model
  error or replication-failure claim.

Evidence contract:

- Question: what replication results have now been obtained from the published
  RES objects, and what remains unreplicated?
- Baseline: the official published RES main paper, official online appendix,
  and the D176 monograph before D266 integration.
- Pass criterion: the monograph contains a dedicated chapter explaining
  Figure 1, Figures 2--3, Tables 1--2, the reproduced headline
  counterfactual values, the missing sampler-file blocker, the remaining
  Figure 4/Figure 5/appendix blockers, and the nonclaim boundary.
- Veto criterion: the edited chapter must not claim full published-result
  replication, exact MCMC table regeneration, independent Dynare validation of
  the figures, exact OBC validation, or final BGS truth.
- Explanatory diagnostics: D266 generated Figures 1--3, the Tables 1--2
  stored-draw comparison, the D266 claim-status table, and the D266 senior-PI
  readout.
- Artifact to preserve the result: the D176 TeX source, rebuilt D176 PDF, and
  refreshed D176 PDF text extract.

## Figure Embedding Correction 2026-07-01

Problem observed: the D176 monograph chapter discussed regenerated Figure 1,
Figure 2, and Figure 3 graph artifacts, but the rebuilt PDF did not display
those graphs. This is a reader-facing artifact defect. A committee reader
should not have to leave the PDF and inspect the dossier directory to see the
central replication outputs.

Correction contract:

- add the LaTeX graphics package needed to include generated figure files;
- embed the D266 regenerated Figure 1, Figure 2, and Figure 3 PNG artifacts in
  the replication-results chapter;
- caption each embedded figure as an author-path regeneration, not as an
  independent structural validation or final rendered-paper overlay;
- rebuild the D176 PDF and verify that the figure captions appear in the
  extracted text and that the embedded images render.

Nonclaims: embedding these graphs improves reader-facing evidence display. It
does not close formal rendered-figure comparison, exact table regeneration,
appendix replication, exact OBC validation, or final BGS truth.

## Committee Blocker Label

```text
published_results_graph_table_replication_dossier_missing
```

This blocker remains open until the D266 dossier has row-level coverage of the
official published results and generated artifacts or precise blockers for every
required figure/table/key result.

## Result Of This Patch

Status: blocker installed, dossier not yet executed.

Created initial dossier directory:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/`

Created initial inventory:

`published_results_inventory.tsv`

Patched the D176 monograph so the committee blocker list now has seven gates,
including the missing published-results graph/table replication dossier.

Nonclaim: no published figure, table, appendix figure, appendix table, traceplot,
or full published-results replication was completed by this D266 patch. The
current pass only makes the blocker explicit and actionable.
