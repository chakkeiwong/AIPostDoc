# BGS Scalar-To-Vector Route Bounded Repair Result

Date: 2026-08-11

Status: `superseded_failed_no_material_reader_path_improvement`

## Supersession Notice

This record describes the earlier bounded attempt, not the current canonical
artifact. That attempt preserved the repeated scalar derivation in the
continuous route and therefore did not materially improve the reader's path;
its build and inventory evidence was incorrectly treated as sufficient
readability evidence. It is superseded by
`docs/AIpostdoc/results/bgs_lower_bound_chapters_8_11_semantic_recomposition_result_2026_08_11.md`,
which records the later semantic recomposition and its remaining limits.

## Question And Baseline

The repair asks whether the second scalar lower-bound route can retain its
arbitrary-floor equations and verification rows without presenting the same
duration lesson twice, and whether the reader can see that the distinct
contribution begins with the vector regime system.

The exact baseline is the 532-page successor with TeX SHA-256
`597c82550755cdd6f3bf0291644650d8c1d792e814b1d334a34377e96a290e33`
and PDF SHA-256
`e0fed50ef4739c94580e24f9e77116c27e60ff84eda357b2e291dafeb93aff24`.
The protected 523-page comparators remain unchanged.

## Reader-Facing Delta

The live Chapter 8 route now does three explicit jobs:

1. It identifies the repeated scalar block as a generalization from a zero
   floor to an arbitrary floor, with explicit slack and binding rows.
2. It treats the repeated numerical values as a regression check on that
   generalization, not as a second discovery of duration dependence.
3. It marks the vector regime matrices, dimension and row maps, backward
   conditional rules, singularity diagnosis, and QL example as the distinct
   contribution.

The existing visual prompts were revised to show this dependency. An initial
comparison graphic had colliding labels in the rendered PDF; it was replaced
with a four-step flow and re-inspected.

No displayed equation, label, numerical value, inequality, source boundary,
or scientific conclusion was removed or changed. The live route delta is 48
inserted and 52 deleted prose lines in
`parts_ii_iii_causal_reader_route.tex`, plus two visual-prompt definitions.

## Verification

The canonical successor rebuilt with:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error -synctex=1 \
  -outdir=/tmp/bgs_bounded_recovery_2026_08_11 \
  bgs_reader_journey_transition_repair_2026_08_09.tex
```

The final isolated artifact has 532 pages and was copied to the dated
successor PDF. Its SHA-256 is
`7fe3066cf8a1c20415ccf339c586b2c786b39a57a22322ec87c5a7c765c3693f`.
The final log has no undefined references or citations, multiply defined
labels, fatal errors, or emergency stops. Compiled technical inventories remain
exactly 1,234 labels, 958 equation labels, 247 visual placements, and 20
visual-recall markers.

Physical PDF pages 162--168, corresponding to printed pages 144--150, were
inspected individually at normal resolution after the final build. The edited
heading, prose, equations, vector handoff, and revised visual are legible and
unclipped.

## Decision

| Decision field | Verdict |
|---|---|
| Primary reader criterion | Pass for the bounded scalar-to-vector route |
| Mathematical/source veto | Pass: formulas, labels, values, and claim boundaries preserved |
| Rendering veto | Pass after repairing the colliding visual |
| Main uncertainty | The rest of the 532-page manuscript has not been repaired or regressed by this bounded pass |
| Next justified action | Continue with the next diagnosed semantic block, using one-writer bounded TeX/PDF deltas |
| Not concluded | Whole-document readability, mathematical truth of every row, exact BGS replication, release readiness, or human acceptance |

The broader status remains `whole_document_paragraph_section_audit_in_progress`.
This repair is real reader-facing progress at one diagnosed restart; it is not
whole-document completion.
