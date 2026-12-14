# Chapters 6–11: source-preservation review

Reviewer: `math_plan_review`. Date: 2026-10-22. This is the implementer's
preservation audit, not independent mathematical acceptance of the implementer's
repairs. The colleague's mathematical and rendered review is recorded separately
in `chapters_6_11_independent_regression.md`.

No missing substantive content was found in the 299 assigned changed spans.
Every old/new span was read. Known incorrect equations and unsupported
inferences were replaced by explicit corrected arguments, with source
discrepancies retained where applicable. This conclusion is limited to the
assigned spans; it does not certify the entire manuscript or human comprehension.

## Exact comparator and scope

The protected August source is
`docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/`.
The corresponding protected PDF has SHA256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
The candidate is the frozen `build_evidence/integrated_v5/source/` tree,
whose 548-page PDF has SHA256
`9e90c2bb4b516d79afc7b775f521393c85ce942612a6c1ed51ae55194e074ffb`.
All eight old/new source hashes are recorded and verified in
`chapters_6_11_preservation_spans.json`.

The assigned baseline ranges are lines 2005–6339, 6392–6662, 6989–7358 and
7433–7730 of `bgs_mathematical_economic_teaching_reconstruction.tex`, and
1354–2054 of `parts_ii_iii_causal_reader_route.tex`, plus the complete
`sme_scene_obc.tex` and `sme_scene_efficient_obc.tex` files. Inactive
sourcecompact blocks and root-owned ranges are excluded. The JSON retains
the exact old/new text and locations for every changed span.

The skeptical preflight rejects page count, equation-label retention and
compilation as substitutes for preservation. The question is whether a
substantive equation, derivation, assumption, citation, qualification or finding
has disappeared without a justified replacement or retained location. Each
changed passage must be read; an unexplained loss would block the affected
repair. Citation and label checks are supporting completeness diagnostics.
They cannot establish that a retained formula is correct.

## Substantive dispositions

| Assigned spans | What was preserved, corrected or expanded |
| --- | --- |
| P001–P070: GK foundation | The household, intermediary, household-arbitrage, consol, production, pricing and fiscal sequence remains. Repairs distinguish the nominally safe contract from its risky real payoff, internal habit from external habit, fixed-portfolio value from optimized homogeneity, and weak binding from strict binding. Bank survival and terminal assumptions are added. The QE result remains conditional on constrained intermediary capacity. The household holdings response, priced cash flows and positive-tax convention are corrected. The consol derivation retains its finite terminal term before taking an expectation limit; the source's different reciprocal-expectation expression is displayed explicitly. Calvo and fiscal source discrepancies remain visible. First-order resource closure is distinguished from exact nonlinear closure. |
| P071–P150: SW primitives and investment | The demand, production, household, investment, resource, habit-Euler and capital-return chain remains. Productivity is exponentiated, raw logs and detrending are defined, and the resource hats are derived from levels. Missing growth factors, dates, gross/net output weights and real/nominal conversions are supplied. The raw-ratio investment FOC is derived at the growing reference. Primitive and divided investment shocks, including their innovations, are mapped consistently. Literal BGS shock omissions and code/source distinctions are retained. |
| P151–P204: SW price/wage derivations and measurement | Reset-profit derivatives now distinguish elasticity level from curvature and justify first-order steady weights using a zero steady FOC. Kimball attenuation enters the reset response; aggregation remains unattenuated. The wage clock, trend convention and future real-wage drift are explicit. Price and wage coefficient interpretations remain before the expanded derivations. Flexible wages retain their steady markup. Every measurement-vector row remains, with the exact net-rate map and its steady-rate Jacobian. Source typos and alternative conventions remain disclosed. |
| P205–P240: OccBin and Boehl source derivations | The regime equations, backward recursion, augmented state, conditional transition maps, finite sums and terminal control solve remain. Added assumptions identify the anticipated path, stable reference, single binding spell, full-control-rank condition and complete-tail sign obligation. Printed source inconsistencies are distinguished from the corrected algebra. Rank deficiency is separated into redundancy, inconsistency and indeterminacy; the false claim that rotation cures the latter cases is withdrawn. |
| P241–P271: causal route and repeated examples | Local input paths point to the release copy. The scalar example is repaired consistently, including its ordinary continuation and complete positive tail. The one-date guess fails its next-date exit test; the two-date guess passes under the stated coefficients. The NK matrices retain the natural-rate term, policy forcing and rate intercept. Repeated descriptions retain the outside-spell OR condition and distinguish a few checked dates from a complete-tail proof. |
| P272–P299: the two OBC scenes | The scenes use the same rate coordinates, intercepts and repaired scalar example as the derivation chapters. Single-spell, stable-tail and rank assumptions are stated. The original forward values 1, 1.8 and 2.44 remain as forward values; the distinct terminal-conditioned controls are corrected to −1.25, −2.8125 and −4.765625. The chapter transition now follows the actual GK/SW → OccBin/Boehl → BGS order. |

The per-span JSON supplies the finer dispositions and their repair/source
witnesses. Its 299 adjudications comprise 283 substantive corrections or
expanded explanations, six substantive insertions, nine formatting/path-only
changes and one retained-condition deletion. These counts describe coverage;
they are not acceptance criteria. No span remains pending.

Only two spans are deletions without replacement text. P055 removes an
unnecessary page break. P173 removes a transitional sentence whose substantive
fixed-aggregate condition is retained in P171. The price coefficient discussion
is retained at frozen mathematical-source lines 5912–5953; the wage lag,
expectation, markup and indexation interpretations remain at lines 6154–6178.
The expanded derivations therefore do not obtain clarity by dropping the
earlier economic explanations.

## Citation and equation-label check

All 242 distinct labels and all nine citation keys in the scoped August
source remain in their corresponding candidate files. The changed-span
comparison finds no citation occurrence removed. One label occurrence moves:
`eq:sw-price-index-linear` leaves P154 and appears in P153 at candidate
line 6020, attached to the corrected unattenuated price-aggregation equation.
That relocation was inspected directly. The per-file sets, baseline ranges,
source hashes and missing-key lists are recorded in the JSON.

These checks were performed against the frozen source, not the live editing
tree. The exact old/new passages were also compared with
`math_repair_record.md`, `chapters_6_11_repair_map.md`, the Chapter 7 and
Chapters 8–13 diagnoses, and the independently authored
`chapters_6_11_independent_regression.md`. Existing symbolic results remain
bound to their original source hashes; they are not relabeled as new runs.

## Remaining boundary

This review establishes no unexplained substantive loss in the inspected
author-owned spans. Mathematical acceptance uses the independent colleague
review, not this author audit. V5 evidence remains tied to the V5 hashes;
forthcoming V6 edits require their own delta verification. The local-neighborhood
axis overlap on V5 PDF36 and the attached `Chapter3` on PDF49 are root-owned
presentation repairs and still await inspection in the rebuilt PDF. Final
whole-document acceptance and human comprehension remain separate decisions.
