# AI Junior PI Name-To-Content Build Repair Review

Date: 2026-06-16

Reviewed artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Plan:

```text
docs/plans/ai_junior_pi_build_substance_blueprint_repair_2026-06-16.md
```

## Actual-Reader Failure

The user identified a material proposal failure:

```text
this has a lot of names but no actual content about the names in the build part.
This will backfire badly.
```

This is a real proposal risk. A skeptical professor or industrial practitioner may read an
architecture vocabulary pile as vaporware, even when the intended product is substantive.

## Repair Standard

The repair used two rules:

```text
NAME_TO_CONTENT_REPAIR
FIRST_OCCURRENCE_CONTENT_RULE
```

Every important build name must either show purpose, fields, producer, consumer, enabled rule, and
first test/side effect, or be demoted to plain language. When an architecture or build name first
appears, it must immediately show the ordinary artifact behind it: file or command, input, output,
fields, side effect, and first failing test.

## Claude Read-Only Review

Claude was run as a read-only reviewer using:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh
```

Verdict:

```text
PASS_WITH_LIMITS
```

Must-fix issues:

1. The architecture section still had a brief architecture-wall effect because labels such as task
   intake, state store, agent adapter, action classifier, gate, protected wrapper, and output writer
   appeared before enough concrete ownership.
2. The bad-paper lane still described witness-authority graph, guard ledger, candidate-family
   packet, and restart block injector with too much prose and not enough compact first-instance
   payload.

## Applied Repair

The proposal was patched after Claude review:

- The first architecture encounter now starts with the run directory:
  `contract.json`, `evidence.jsonl`, `actions.jsonl`, `gate_verdict.json`, `packet.md`, and
  `restart.json`.
- The early "First Build" list of abstract build nouns was replaced with file outputs and blocked
  side effects: `review_packet.md` absent when review preparation blocks; no `.mod` file when
  model-file creation blocks.
- The bad-paper section now shows miniature rows for `source_fragments.jsonl`, `branches.jsonl`,
  `guards.jsonl`, and `candidate_family.json` before introducing internal labels.
- MCP/tool boundary prose now pairs each command with input, output, blocked output, and first test.
- Residual front-door phrases that could trigger the same name-pile reaction were removed or
  demoted.

## Verification

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
```

Result:

```text
PDF built successfully.
PDF pages: 62.
Text extraction succeeded.
Warning/error grep: no matches.
Old CamelCase product-name residue scan: no matches for the targeted old-name list.
```

## Review Verdict

```text
CLOSED_PASS_NAME_TO_CONTENT_REPAIR_WITH_LIMITS
```

The repair materially reduces the vaporware/backfire risk by making the build layer cash out names
into files, commands, example rows, side effects, and tests. It is not a product implementation and
does not prove product capability. It is a proposal-prose/design repair that makes the build story
more concrete and harder to dismiss as a templated prompt or skill-file wrapper.

## Non-Claims

This review does not claim product implementation, executable fixture existence, product capability,
funding readiness, proposal acceptance, implementation readiness, BGS correctness, thesis progress,
runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy.
