# BGS Lower-Bound Chapters 8--11 Semantic Recomposition Result

Date: 2026-08-11

Status: `verified_material_reader_path_improvement_human_acceptance_pending`

## Scope And Contract

This bounded repair targets the lower-bound reader path in Chapters 8--11.
The intended reader is a prepared macroeconomic reader who can follow the
household, firm, bank, and policy equations but should not have to learn the
same scalar duration mechanism twice. The repaired route must:

1. teach the scalar duration mechanism once;
2. state the arbitrary-floor slack and binding rows;
3. move directly to vector regime stacks and source-specific OccBin and Boehl
   representations;
4. preserve equations, derivations, numerical checks, source boundaries, and
   nonclaims in the same volume; and
5. leave whole-document and human-reader acceptance open unless separately
   established.

The protected baseline is the 532-page artifact frozen at
`/tmp/bgs_lower_bound_repair_baseline_20260811/bgs_reader_journey_transition_repair_2026_08_09.pdf`.
Its SHA-256 is
`7fe3066cf8a1c20415ccf339c586b2c786b39a57a22322ec87c5a7c765c3693f`.
The baseline TeX SHA-256 is
`597c82550755cdd6f3bf0291644650d8c1d792e814b1d334a34377e96a290e33`.

The canonical repaired artifact is
`docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09.pdf`.
Its SHA-256 is
`e0d6260ced6bd06c7532b2b39c416445991c6433053f220b1d61ffd4898e496f`.
The canonical TeX wrapper is
`docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09.tex`.
The isolated final build used `latexmk -g -pdf -interaction=nonstopmode
-halt-on-error -synctex=1` with output directory
`/tmp/bgs_lower_bound_repair_candidate_r3_20260811`.

The candidate has 530 pages. The build log has no undefined references or
citations, multiply defined labels, fatal errors, or emergency stops.

## Semantic Delta

The continuous route now has this dependency:

Chapter 8: one scalar duration lesson, arbitrary-floor rows, then vector
regime stacks.

Chapter 9: the `(l,k)` spell, geometric sums, terminal manifold, and sign
test.

Chapter 10: exact OccBin regime systems and backward conditional rules.

Chapter 11: Boehl's generic vector max system, state-control form, closed-form
maps, QL preprocessing, affine recursion, printed branch/sign issues, and
selection and failure classification.

Part IV: BGS mapping.

The longer one- and two-period scalar substitutions, the source New Keynesian
example, and the scalar Boehl spell check were not deleted. They were moved
to a same-volume backmatter chapter, the Lower-Bound Scalar And New Keynesian
Concordance, so the main route does not ask the reader to relearn duration
before reaching the vector and source-specific contributions.

The principal source edits are in:

- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/parts_ii_iii_causal_reader_route.tex`
- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/bgs_forensic_opening_repaired_main.tex`
- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/bgs_mathematical_economic_teaching_reconstruction.tex`
- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/parts_ii_iii_detailed_derivation_layer.tex`
- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/visual_master_catalog.tex`

The concordance inputs are:

- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/lower_bound_scalar_duration_concordance.tex`
- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/lower_bound_occbin_nk_concordance.tex`
- `docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/lower_bound_boehl_scalar_concordance.tex`

## Reader-Path Arrival

The table gives physical PDF pages, not printed chapter-page numbers.

| Reader milestone | Baseline | Candidate | Interpretation |
|---|---:|---:|---|
| Vector regime stacking | 165 | 164 | The vector contribution begins immediately after the arbitrary-floor rows. |
| Chapter 9, efficient representation | 169 | 168 | The duration index and geometric representation arrive sooner. |
| Chapter 10, source OccBin systems | 178 | 176 | The source system is introduced without a second scalar teaching route. |
| Chapter 11, efficient-OBC source system | 189 | 180 | State-control and source-specific computation arrive earlier. |
| QL preprocessing | 196 | 186 | The rank and block issue is reached as part of the source method. |
| Part IV, BGS reconstruction | 201 | 190 | The BGS mapping follows the method route rather than a delayed technical dump. |
| Same-volume scalar/NK concordance | No distinct layer | 520--528 | Preserved detail is available without interrupting the main route. |

Every physical PDF page 159--191 was rendered and inspected at normal
resolution after the final build. Concordance pages 520--528 were also
rendered and inspected. The inspected pages showed no repaired-route clipping,
broken equation hierarchy, colliding visual labels, or missing transition
heading.

## Preservation And Build Evidence

The final isolated build has exact inventory parity with the protected
baseline:

| Inventory | Baseline | Candidate |
|---|---:|---:|
| Named labels | 1,234 | 1,234 |
| Equation labels | 958 | 958 |
| Visual anchors | 247 | 247 |

The candidate also retains the 20 visual-recall markers recorded by the build
inventory. Inventory parity is preservation evidence only; it is not a
readability score or a mathematical proof.

## Four Ledgers

| Ledger | Verdict | Evidence and limit |
|---|---|---|
| Reader comprehension | `verified_material_local_improvement` | The scalar lesson is taught once in the continuous route; vector stacking, OccBin, efficient OBC, QL, and BGS mapping become the successive new questions. This is a bounded author-side verdict, not independent-reader acceptance. |
| Mathematical integrity | `targeted_preservation_pass_full_truth_not_checked` | Displayed equations, labels, numerical values, inequalities, and source-derived blocks were preserved by source comparison and exact inventory parity. Every equation in the 530-page volume was not independently rederived in this pass. |
| Source fidelity | `targeted_route_boundary_preserved` | Scalar derivations were moved to an attributed same-volume concordance; the continuous route identifies OccBin and Boehl as source-specific method layers and keeps BGS claims qualified. Whole-document source auditing remains outside this bounded result. |
| Typography and rendering | `targeted_render_pass` | Physical pages 159--191 and 520--528 were inspected after the final build; no clipping or hierarchy defect was found in those pages. This does not certify every page of the 530-page PDF. |

## Decision

The bounded semantic repair passes its primary reader criterion. It is a
material reader-path improvement relative to the protected baseline because it
changes the order and role of the material: scalar duration is a prerequisite,
not the repeated contribution; vector regime stacking is the first distinct
contribution; OccBin and efficient OBC are then introduced as exact source
representations; and BGS-specific reconstruction follows those prerequisites.

The result does not establish whole-document readability, mathematical truth
of every equation, exact BGS replication, scientific correctness, release
readiness, or a positive human/PI verdict. Human acceptance remains pending.

## Post-Run Red Team

The strongest alternative explanation is that the candidate merely shortened
the route and that the removed scalar detail is still needed at the point of
use. The same-volume concordance, explicit cross-reference, preserved labels,
and inspected concordance pages address that risk, but an independent reader
could still find the handoff too compressed. A reader who cannot reconstruct
the vector rows from the arbitrary-floor lesson would overturn the local
reader verdict and trigger another same-artifact repair.

The weakest evidence is the author-side rendered inspection: it is not an
independent reader or PI judgment, and it covers the repaired route rather than
the entire manuscript.

## Next Action

Obtain an independent low-context reader verdict on the repaired route and
keep the no-build gate closed. Do not label this bounded result as whole-volume
readability or human acceptance.
