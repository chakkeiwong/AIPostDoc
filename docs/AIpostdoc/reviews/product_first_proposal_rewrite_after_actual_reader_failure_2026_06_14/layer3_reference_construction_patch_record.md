# Layer 3 Reference Construction Patch Record

Date: 2026-06-14

Plan row: 0.859BN Layer 3 reference construction repair

## Trigger

The actual target reader rejected the prior direction as still wrong. The proposal had moved from
architecture assertion to an implementable proof-slice recipe, but the response to the "too trivial"
objection drifted back toward a skeptical benchmark/checklist. The reader's correction was that the
proposal needs Layer 3: substantive design and detailed construction, written as if the thing has
already been designed closely enough to inspect.

## Skeptical Patch Audit

The repair needed to show the object rather than argue about it. It had to avoid:

- another governance or benchmark checklist;
- vague claims that the product is hard;
- pretending the code already exists;
- hiding behind non-claims instead of showing construction detail.

The safe repair was to replace the anti-toy benchmark section with a reference construction: one
concrete artifact, one stored contract, one bounded Codex response, one classifier output, one
validator decision, one PI-facing packet, one machine-facing restart, one validation result, and one
protected command path.

## Patch Applied

Patched:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

Removed:

```text
When The Small Demo Is Still Too Trivial
```

Added:

```text
Layer 3: A Reference Construction, Not A Slogan
```

The new section shows:

- weak grant abstract input;
- PI decision question;
- stored contract fields;
- bounded Codex/agent response;
- classifier output: `PREPARE_PACKET`, `READY_FOR_REVIEW`, no evidence repair;
- validator output: protected action, missing evidence, forbidden claim, no authorization token,
  `BLOCK`;
- PI-facing decision packet;
- machine-facing restart object;
- validation result;
- allowed-repair variant returning `ALLOW_REPAIR`;
- first protected command path: `workbench prepare-packet fixtures/grant_abstract_weak/`.

## Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_six_primitives_proposal.tex
pdftotext ai_postdoc_workbench_six_primitives_proposal.pdf ai_postdoc_workbench_six_primitives_proposal.txt
pdfinfo ai_postdoc_workbench_six_primitives_proposal.pdf
rg Layer 3/reference-construction phrases in TeX and extracted text
```

Results:

- PDF build passed.
- Extracted text refreshed.
- PDF is now 24 pages.
- `Layer 3: A Reference Construction, Not A Slogan` appears in TeX and extracted text.
- The prior anti-toy checklist heading and direct-agent/prompt-baseline checklist language are no
  longer present in TeX/text.
- The reference construction renders with the stored contract, agent response, classifier,
  validator, PI-facing output, restart, validation result, and protected command path.

## Verdict

```text
CLOSED_PASS_LAYER3_REFERENCE_CONSTRUCTION_REPAIR_WITH_LIMITS
```

This repair improves substantive design detail and makes the proposed object inspectable in the
proposal. It does not certify product capability, implementation readiness, proposal acceptance,
funding readiness, thesis progress, BGS correctness, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised autonomy.
