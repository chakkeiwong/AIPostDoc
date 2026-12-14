# Scholarly Readability M3 Minimal-Capability Decision

Date: 2026-07-19

Status: `COMPLETED_MINIMAL_SKILL_UPDATE_NO_RUNTIME_BUILD`

## Decision

Do not build a new readability runtime, controller, schema family, plugin, or
MathDevMCP prose subsystem.  M1 and M2 show that the missing capability is a
compact authoring discipline that belongs inside the existing
`repair-scholarly-readability` skill:

```text
author the argument and reader-belief state before prose
-> derive section order from necessary belief changes
-> use sources, equations, or design objects as evidence roles
-> preserve the full technical content in a mapped reader route
-> verify the rendered artifact against the frozen reader questions
```

The existing skill has been updated with that behavior and validates.  No new
script or repository control artifact was required.

## Baseline And Evidence Contract

Baseline: direct Codex plus the pre-M3 `repair-scholarly-readability` skill and
ordinary TeX/PDF tools.

Question: which behavior demonstrated in both M1 and M2 is missing or too weak
in that baseline, and what is the smallest reusable change that preserves it?

Primary criterion: retain only components with observable cross-genre reader
value.  Compilation, surface counts, reviewer preference, and artifact volume
are explanatory diagnostics only.

Vetoes:

- new infrastructure without a repeated failure that requires it;
- a schema or sidecar treated as readability progress;
- local section polish substituted for a document argument;
- generic transitions or callout boxes without semantic recomposition;
- universal-writing claims from two bounded artifacts.

Artifact: this decision record plus the updated installed skill.

## Cross-Artifact Comparison

| Dimension | Direct Codex plus prior skill | M1 literature synthesis | M2 product proposal | Decision |
| --- | --- | --- | --- | --- |
| Baseline and rendered inspection | Already explicit and useful. | Used. | Used. | retain unchanged |
| Local section teaching sequence | Already explicit and useful. | Necessary but not sufficient. | Necessary but not sufficient. | retain unchanged |
| Math/source/rendering separation | Already explicit and useful. | Preserved 24 displayed units and source boundaries. | Preserved design fixtures and implementation boundaries. | retain unchanged |
| Live competing explanation before prose | Not required globally. | Prevented a paper-by-paper outline. | Prevented a component-inventory outline. | add to existing skill |
| Reader belief before/after each turn | Only implicit in local questions. | Produced four necessary explanatory revisions. | Produced four necessary product-design revisions. | add to existing skill |
| Why the next section is necessary | Asked locally but not used to derive the whole outline. | Made BCRM, Nakamura--Steinsson, Rubbo, and the comparison follow cumulatively. | Made enforcement, lineage, scope, persistence, and the MVP follow cumulatively. | strengthen in existing skill |
| Falsifiable endpoint | Requested decision was present, but not consistently derived from the argument. | Ended in a nested scientific comparison and invalidity boundary. | Ended in a simpler-baseline product falsifier. | add to existing skill |
| Content-preservation map | General preservation rule existed. | Prevented shortening of the dossier slice. | Preserved every trace unit while expanding the explanation. | make explicit in argument state |
| New runtime or structured state service | No observed need. | Manual state survived the bounded pass. | Same method transferred without redesign. | reject |

## Skill Delta

Updated files:

- `/home/chakwong/.codex/skills/repair-scholarly-readability/SKILL.md`
- `/home/chakwong/.codex/skills/repair-scholarly-readability/agents/openai.yaml`

The change adds one concise `Author The Argument Before Prose` section, connects
local section repair to the cumulative argument, and adds two prohibitions
against source-order synthesis and cosmetic belief-update boxes.  The trigger
description and UI prompt now include coherent argument construction.

Final hashes:

- `SKILL.md` SHA-256:
  `79a728fada36f82a7d4e0208eb2a1d46699f2e1247c1b21d8f3e3051614a308a`
- `agents/openai.yaml` SHA-256:
  `e111f3d5640582eca6632a4dee4c6aff2434ff3c7ebfcb68fbd4afcd3cf4fba4`

Validation:

```text
Skill is valid!
```

The existing scripts, equation rubric, TeX interface checks, and MathDevMCP
boundary were not changed.

## Retained Components

- freeze reader, purpose, claim, artifact, and shared-worktree boundaries;
- inspect the rendered baseline and identify actual reader confusion;
- author the live puzzle, competing explanations, evidence turns, reader-belief
  updates, section necessity, unresolved frontier, and falsifier before prose;
- derive the outline from the argument rather than source or component order;
- map every retained source unit back into the repaired artifact;
- repair the actual TeX/PDF;
- keep comprehension, mathematics, source fidelity, and rendering separate;
- answer the frozen reader questions from the rendered artifact.

## Rejected Components

- a new authoring runtime or controller;
- a required JSON schema or database for argument state;
- a new Codex plugin separate from the existing skill;
- automatic prose scoring as a promotion criterion;
- full-document MathDevMCP auditing for a narrative failure;
- mandatory external review rounds;
- page, word, box, bridge, or source counts as readability targets.

## Kill And Repair Criteria

The skill addition should be removed or revised if any of the following occurs
in the next canonical integration:

- the argument state produces no material TeX/PDF body delta;
- the same reader result is obtained with the prior local section rubric alone;
- source, equation, assumption, or nonclaim content is lost;
- the result is mainly shorter;
- the document gains repeated boxes or transition phrases but retains the same
  source-unit architecture as its explanatory spine;
- maintaining the state costs more than it saves in drafting or restart effort;
- the method cannot explain why each major section follows from the prior one.

A repeated context-loss failure may later justify a tiny persistence aid, but
no such failure has been demonstrated by M1 or M2.

## Next Action

Proceed to M4 on the canonical 115-page full-content reader edition.  Preserve
the accepted file as the baseline and create a separate candidate.  Integrate
the demonstrated argument into the bounded Part I path from network accounting
through BCRM, Nakamura--Steinsson, and Rubbo, with the Pasten--Schoenle--Weber
section serving as the explicit boundary to the distinct shock-origin question.
The rest of the technical body remains present and unchanged except for any
strictly necessary reader-route references.

