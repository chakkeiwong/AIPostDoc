# AI Junior PI Full Proposal v0 Close Record

Date: 2026-06-15

## Objective

Expand the AI Junior PI prospectus into a beginning-to-end full proposal v0 that can be read from
opening motivation through product definition, two flagship capabilities, architecture, build plan,
evaluation, roadmap, evidence drawers, and close.

## Result

```text
CLOSED_PASS_AI_JUNIOR_PI_FULL_PROPOSAL_V0_WITH_LIMITS
```

The full proposal v0 was written, repaired, compiled, text-extracted, and locally reviewed.

Update after successor row `0.859BT`: the same proposal artifact has now been expanded with a
Layer 3 flagship-capability build-spec and fixture layer. The current rendered PDF is 39 pages.
The original 34-page v0 close remains the historical close for row `0.859BS`; the current artifact
state is recorded in `layer3_expansion_close_record.md`.

Update after successor row `0.859BU`: the same proposal artifact has now been expanded with Layer 4
architecture, design alternatives, adoption/trust path, and evidence-drawer design. The current
rendered PDF is 46 pages. The Layer 4 state is recorded in `layer4_expansion_close_record.md`.

Primary artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Companion artifacts:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/execution_note.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/local_reader_review.md
```

## Verification

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "Overfull|Underfull|Warning|Error" ai_junior_pi_full_proposal_v0.log
```

Observed evidence:

```text
PDF pages at 0.859BS close: 34
Current PDF pages after 0.859BT Layer 3 expansion: 39
Current PDF pages after 0.859BU Layer 4 expansion: 46
Final LaTeX build after 0.859BU: pass
Final strict warning/error grep after 0.859BU: no matches
Text extraction: pass
```

## Material Delta

The v0 expands beyond the prospectus by adding a complete proposal path and repairing the most
important skeptical-reader pressure points:

- the product thesis is AI Junior PI, not Workbench alone;
- Workbench/control-harness material is framed as mechanism layer;
- Capability 1 is bad-paper reading and research reconstruction;
- Capability 2 is proposal and paper development;
- each flagship capability has direct-agent failure modes, object models, walkthroughs, blocks, and
  acceptance tests;
- the build plan names work packages, protected wrappers, evaluation harness, and productization;
- the proposal explicitly explains why this is not a weekend CLI wrapper around Codex or Claude;
- evidence drawers are organized by reviewer questions rather than internal file names.

## Recommended Next Frontier

```text
USER_TARGET_READER_READ_OF_AI_JUNIOR_PI_FULL_PROPOSAL_V0
```

If the user accepts the overall spine, the next writing/build frontier should be:

```text
USER_TARGET_READER_READ_OF_46_PAGE_AI_JUNIOR_PI_PROPOSAL
```

The Layer 3 expansion was executed under `0.859BT`, and the Layer 4 expansion was executed under
`0.859BU`. The next step is a human target-reader read of the current 46-page artifact before
adding Layer 5 appendices or executable fixture package plans.

## Non-Claims

No product capability, implementation readiness, funding readiness, proposal acceptance, BGS
correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy is claimed.
