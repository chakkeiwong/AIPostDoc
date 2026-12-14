# AI Junior PI Build-Substance Blueprint Repair Plan

Date: 2026-06-16

Master frontier:

```text
AI_JUNIOR_PI_BUILD_SUBSTANCE_BLUEPRINT_REPAIR
```

Antecedent:

```text
0.859BX. completed AI Junior PI target-reader read and Capability 2 story repair
```

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Actual-Reader Failure

The proposal is better after the story-first repairs, but the build layer still does not inspire
confidence. It sounds skeletal and at times like vaporware: component names, work packages, and
acceptance slogans are present, but the reader cannot yet visualize the actual first repository,
interfaces, records, gate logic, fixtures, and staged implementation path.

This is a material proposal failure. Story sells the door; build substance earns trust.

## Second Actual-Reader Failure

The first build-substance patch compiled and added repository layout, commands, records, gate
logic, tests, and a month ladder. That is an improvement, but it is still not enough for the
actual reader standard. It can still be read as a list of plausible product nouns rather than a
convincing implementation plan.

The stronger repair must show the moving parts at the code-path level:

- which module owns which decision;
- which side effects are allowed or forbidden;
- what the model worker is not allowed to decide;
- how a protected wrapper prevents the wrong output file from being created;
- what the first pytest-style assertions look like;
- why the hard work is reliability across messy research fixtures, not merely writing a wrapper
  around Codex or Claude.

This second failure does not invalidate the product thesis. It says the proposal has not yet made
the build thesis emotionally and technically credible enough.

## Third Actual-Reader Failure

The proposal now has a visible build path, but the build layer still contains too many named
objects whose contents are not explained where the reader needs them. This can backfire badly. A
technical reviewer may read names such as `ReaderContract`, `MechanismMap`, `AmbiguityBranch`, or
`CandidateImplementationProposal` as architecture inflation unless each one immediately earns its
place.

Repair rule:

```text
NAME_TO_CONTENT_REPAIR
```

Every important build name must either show:

- the human purpose;
- the minimum fields;
- who creates it;
- who reads it;
- the first rule it enables;
- the first test or side effect it changes;

or be demoted to plain language and removed from the build plan.

## Fourth Actual-Reader Failure

The latest repair improved the later object cards, but the first encounter with the build section
still begins with names such as task intake, state store, agent adapter, action classifier, gate,
protected wrappers, output writers, witness graph, branch manager, guard ledger, and diagnostic
classifier. Even if those names are explained later, the reader has already had the dangerous
reaction:

```text
This sounds like a pile of architecture names, not a thing being built.
```

That reaction is fatal in a proposal. The repair must therefore obey a stricter first-occurrence
rule:

```text
FIRST_OCCURRENCE_CONTENT_RULE
```

When an architecture or build name first appears, it must immediately show the ordinary artifact
behind it: the file or command, input, output, fields, side effect, and first failing test. If the
proposal cannot do that at the first occurrence, the name should be delayed, demoted, or removed.

## Objective

Patch the same proposal artifact so the build plan reads like a concrete implementation blueprint
for a rough prototype, not a slogan list.

The repair must show:

- what files/modules are built first;
- what commands or API calls exist;
- what state records look like;
- how action classification and gating work;
- what protected transitions are implemented first;
- what fixture folders contain;
- what tests a first-year PhD student or engineer can write;
- what the month-1, month-2, and month-3 build milestones actually produce.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| adding more abstract prose | `MATERIAL FLAW TO AVOID`: repair must include concrete interfaces, records, and test examples |
| overclaiming production readiness | `PASS_WITH_LIMIT`: describe rough prototype only |
| pretending the first build solves research autonomy | `PASS_WITH_LIMIT`: first build proves protected transitions on fixtures |
| hiding implementation behind MCP or agent language | `MATERIAL FLAW TO AVOID`: specify local package/CLI first, MCP later |
| making the section dry | `PASS_WITH_REQUIREMENT`: write in professional human language, not only tables |

Audit verdict:

```text
PASS_FOR_BUILD_SUBSTANCE_BLUEPRINT_REPAIR
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the build layer be repaired so a skeptical professor/industrial practitioner can visualize a real rough prototype rather than vaporware? |
| baseline | 51-page proposal after dual capability front-door repair |
| primary criterion | build section contains concrete repository layout, commands/API surfaces, state records, gate logic, fixtures, tests, and month-by-month implementation milestones |
| veto diagnostics | still reads as slogans; says CLI/workflow without examples; names modules without interfaces; lacks negative-control tests; claims production readiness |
| explanatory diagnostics | rendered text scan for repository layout, command examples, JSON records, validator logic, fixture contents, and milestone outputs |
| result artifact | patched TeX/PDF/text, review, close record, master row |

## Planned Patch

Patch the proposal near `Architecture`, `Build Plan`, and `First Integrated Fixture Suite`:

1. Add a `Concrete MVP Blueprint` section before or at the start of `Build Plan`.
2. Include a repo layout for `juniorpi/`, `fixtures/`, `tests/`, and `runs/`.
3. Include example commands:
   - `juniorpi init-task`
   - `juniorpi propose-action`
   - `juniorpi gate-action`
   - `juniorpi run-fixture`
   - `juniorpi write-packet`
4. Include small example records:
   - `ContractRecord`
   - `EvidenceRecord`
   - `ActionProposal`
   - `GateVerdict`
5. Include first gate pseudocode in readable form.
6. Replace vague work-package acceptance tests with concrete deliverables and tests where needed.
7. Add a three-month rough prototype ladder with week-level or milestone-level outputs.
8. Add module-level implementation contracts and ownership boundaries.
9. Add an end-to-end protected-command path that shows load, classify, validate, block, write
   allowed artifacts, and refuse forbidden side effects.
10. Add a non-delegation rule explaining which decisions cannot be left to the model prompt.
11. Add concrete test skeletons and a months-not-weekend build burden explanation.
12. Add a `Build Objects That Must Earn Their Names` section.
13. Replace or demote named objects in work packages when their content is not shown.
14. Add compact object cards for the first MVP records and the two flagship lanes.
15. Ensure the reviewer can answer "what is inside this object?" without consulting another file.
16. Patch the first architecture encounter so each component is introduced as a concrete file,
    command, run-directory artifact, side effect, and test before or at the same time as its name.
17. Replace abstract bad-paper module labels with ordinary row/file contents first, with internal
    names only as convenience labels.
18. Patch MCP/tool-boundary prose so tool names are paired with exact input, output, allowed file
    creation, blocked file creation, and first wrapper test.

## Non-Claims

This plan authorizes proposal prose repair only. It does not implement the product, certify product
capability, certify funding readiness, certify proposal acceptance, authorize runtime/model-file
work, authorize `.mod`/YAML work, or claim unsupervised autonomy.
