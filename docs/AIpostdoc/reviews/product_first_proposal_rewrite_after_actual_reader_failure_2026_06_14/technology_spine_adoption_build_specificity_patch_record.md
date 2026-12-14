# Technology Spine, Adoption, And Build-Specificity Patch Record

Date: 2026-06-14

Plan row: 0.859BK technology-spine and adoption/build-specificity repair

## Trigger

The actual target reader identified the key remaining gap: the proposal argued that skill files,
prompts, and text records are not enough, but it still needed to say more explicitly what technology
makes the product nontrivial. The missing parts were build specificity, adoption proof, and the
mechanism that turns records into enforceable product behavior.

## Skeptical Patch Audit

The repair had to avoid three bad moves:

- adding another governance section;
- claiming product capability or implementation readiness before a real build;
- leaving the nontriviality argument at the level of better prompts, better memos, or better
  discipline.

The safe path was to name the proposed technical object precisely as an agent control plane:

```text
current state + evidence + proposed action -> allow, block, repair, or ask the human
```

This makes the technology claim inspectable without authorizing implementation.

## Patch Applied

Patched:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

Added early section:

```text
The Technology Spine
```

The section states that AI-PostDoc Workbench is not an LLM and not a document archive. It is an
agent control plane between an agent's fluent recommendation and the tools or claims that
recommendation would activate. It explains typed state, typed proposed actions, validators,
MCP/tool harness enforcement, authorization tokens, and the difference from skill files and reset
memos.

Added later section:

```text
What Would Convince A Builder Or PI
```

The section states the proof standard:

- builder proof: one protected transition with state schema, action classifier, validator,
  MCP/tool boundary, blocked command or blocked claim, and test fixture;
- PI adoption proof: one saved supervisory decision, low PI burden, restart without
  re-litigation, and prevention of a tempting next action the PI would otherwise catch manually.

## Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_six_primitives_proposal.tex
pdftotext ai_postdoc_workbench_six_primitives_proposal.pdf ai_postdoc_workbench_six_primitives_proposal.txt
pdfinfo ai_postdoc_workbench_six_primitives_proposal.pdf
rg technology/adoption/build-specificity phrases in TeX and extracted text
```

Results:

- PDF build passed.
- Extracted text refreshed.
- PDF is now 20 pages.
- `The Technology Spine` appears in TeX and extracted text.
- `What Would Convince A Builder Or PI` appears in TeX and extracted text.
- The extracted text contains the agent-control-plane transition formula, skill-file contrast,
  protected-transition proof standard, and saved-supervisory-decision adoption standard.

## Verdict

```text
CLOSED_PASS_TECHNOLOGY_SPINE_ADOPTION_BUILD_SPECIFICITY_REPAIR_WITH_LIMITS
```

This repair strengthens the proposal's nontrivial technology claim and names the next proof
standard for build specificity and adoption. It does not certify product capability,
implementation readiness, proposal acceptance, funding readiness, thesis progress, BGS
correctness, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy.
