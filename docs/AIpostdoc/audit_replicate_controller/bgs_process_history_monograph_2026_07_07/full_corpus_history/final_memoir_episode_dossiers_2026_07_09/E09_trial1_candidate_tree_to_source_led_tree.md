# E09: From Trial 1 Candidate Tree To Source-Led Tree

## Background

The BGS paper was ambiguous enough that a single corrected model could not be
written confidently at the beginning. Candidate trees were the right idea:
when the paper is unclear, make hypotheses explicit, expand plausible nodes,
and preserve dead ends. The early failure was not that tree search existed.
The failure was that early candidate construction did not begin with a strong
baseline and closest canonical approximation.

## Chronology

Trial 1 created candidate `.mod` files and research packets. Some were useful
diagnostic microscopes: they isolated timing, measurement, parameter, and
constraint issues. But a diagnostic model is not a corrected BGS model. The
senior PI pushed the project back to academic practice: start from known
predecessors and closest executable models. For BGS, that meant building from
Smets--Wouters, Gertler--Karadi, OccBin/OBC sources, and the author pydsge
code. Only then could BGS deltas be inferred responsibly.

The tree became scientific when each node had ancestry: source equations,
code witness, derivation obligation, branch reason, runtime status, and
falsifier. Ambiguity remained, but it was organized.

## Artifacts Inspected

- `M13_source_led_foundation_and_candidate_tree.md`
- `M15_trial_1_candidate_mods_and_tool_lessons.md`
- `M18_trial_1_research_dossiers_and_proposition_packets.md`
- `docs/plans/reviews/bgs_mcts_tree_search_governance_revision/*`
- foundation corpus derivation and code-alignment artifacts

## User Critique

The senior PI objected that the previous candidate search lacked a baseline
and closest approximation. That is not how academics reconstruct models. One
should copy and harmonize the best sources first, then infer deltas.

## Failure Mechanism

Without a baseline, every runtime failure looked equally mysterious. A missing
term could be a typo, a model innovation, a source omission, a notation shift,
or the agent's error. The tree preserved branches but did not yet know where
home was.

## Repair

The tree must begin with a foundation spine: closest canonical paper, closest
executable code, notation contract, baseline derivation, and extension map.
Only then should BGS-specific nodes be expanded.

## Lesson

Candidate trees need roots. Historical forensic reconstruction comes before
free-form debugging.

## Design Implication

The controller needs a `foundation_before_branching` gate. It should block
broad candidate authoring when no canonical baseline, code witness, and
notation contract exist.

## Falsifier

If a paper has no usable predecessor, code, or canonical approximation, the
gate should fall back to explicit no-foundation reconstruction. BGS did have
predecessors and code, so skipping them was not justified.

## Deep Substrate Merge For V32/V33

The deep substrate shows how Trial 1 changed from loose candidate search to
source-led reconstruction.

- `deep_episode_dossiers/M13_source_led_foundation_and_candidate_tree.md`
  records the move from local branches to benchmark model, source equation,
  code witness, and derivation-obligation discipline.
- `deep_episode_dossiers/M15_trial_1_candidate_mods_and_tool_lessons.md`
  records the diagnostic `.mod` lesson: branch files are microscopes, not
  corrected models.
- `deep_episode_dossiers/M18_trial_1_research_dossiers_and_proposition_packets.md`
  records research dossiers as a middle layer between raw artifacts and final
  chapters.

For V32, E09 supports foundation-before-branching, candidate-family ledgers,
and the claim that ambiguity should become ranked hypotheses rather than a
forced singleton. A future final memoir pass can deepen this by adding one
worked node card example.
