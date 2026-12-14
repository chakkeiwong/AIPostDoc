# D446 Phase 05 Subplan: Published-Results Dossier

## Phase Objective

Close or true-block the published-results dossier completeness gap by creating
a row-level status for every official main-paper or appendix object used in the
committee verdict.

## Entry Conditions

- Phase 00 scope freeze passed.
- Phase 04 route labels are available for counterfactual quantities, or precise
  blockers exist.

## Required Artifacts

- `d446_phase05_official_object_inventory.tsv`
- `d446_phase05_verdict_used_object_map.tsv`
- `d446_phase05_graph_table_comparison_status.tsv`
- `d446_phase05_published_results_dossier.md`
- `d446_phase05_result_or_blocker.md`

## Required Checks/Tests/Reviews

- Inventory official RES main-paper and appendix figures/tables/key numerical
  statements.
- Classify each object as verdict-used, background, or not needed.
- For each verdict-used object, record source location, code route, inputs,
  regenerated artifact or precise blocker, comparison method, result, and
  nonclaim.
- For tables, compare extracted printed values numerically where possible.
- For graphs, provide regenerated graph artifacts plus side-by-side,
  coordinate/pixel comparison, or graph blocker.
- Review dossier completeness with Claude or Codex fallback.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does every published object used in the verdict have a row-level replication status? |
| Baseline/comparator | Official RES paper and appendix PDFs, D266-D288 graph/table artifacts, D270 sampler table route, D444 Appendix I-L figures, D445 report. |
| Primary pass criterion | Every verdict-used published object has source, route, artifact/blocker, comparison, result, and nonclaim row. |
| Veto diagnostics | Missing official object rows; graph artifacts without comparison status; table rows without printed-value extraction or blocker; appendix objects silently omitted despite supporting the verdict. |
| Explanatory diagnostics | Pixel/coordinate status, numeric tolerances, artifact hashes, route labels. |
| Not concluded | Independent structural validation unless the route supports it; exact Appendix I-L replication; final BGS truth. |
| Artifact | Published-results dossier. |

## Forbidden Claims/Actions

- No publication-grade replication claim from artifact existence alone.
- No external disclosure of private workspace content without approval.
- No destructive edits.

## Exact Next-Phase Handoff Conditions

Phase 06 may start once every verdict-used object is reproduced at its claim
level or true-blocked with a precise blocker.

## Stop Conditions

Stop only if the official source object cannot be located after bounded local
and public-source inspection, or if required private/paywalled/source materials
are needed for the next step.
