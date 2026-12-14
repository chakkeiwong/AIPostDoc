# Implementable Proof-Slice Recipe Patch Record

Date: 2026-06-14

Plan row: 0.859BM implementable first-proof-slice recipe repair

## Trigger

The actual target reader judged that the first-build architecture was still not enough to convince a
skeptical person. It claimed a controller architecture, but did not yet show enough detail for a
first-year PhD student to implement the proof slice with Codex in a reasonable manner.

The requested standard was: showing, not claiming.

## Skeptical Patch Audit

The repair needed to make the first build concrete without turning the proposal into dry tickets or
claiming that implementation already exists. The proof slice had to answer:

- what files or modules would be created;
- what the first command would do;
- what state fields would be stored;
- how Codex/Claude would be used without becoming the authority;
- what deterministic validator rules would run;
- what negative-control fixture would prove the nontrivial behavior;
- what second fixture would show the system is not merely pessimistic;
- what counts as an actual protected-tool/harness proof later.

## Patch Applied

Patched:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

Added:

```text
A Proof Slice A First-Year PhD Student Could Build
```

The new section gives an implementable first slice:

```text
workbench/cli.py
workbench/state.py
workbench/classify.py
workbench/validate.py
workbench/agent_adapter.py
workbench/gate.py
workbench/writers.py
fixtures/grant_abstract_weak/
tests/test_first_gate.py
```

It gives a day-one command:

```text
workbench check fixtures/grant_abstract_weak/abstract.md --decision internal-review-readiness
```

It defines the five command steps: load `ContractRecord`, ask Codex or a fixture response for
analysis/proposed action, classify the action, validate it against state, and write the packet plus
restart object.

It spells out the small `ContractRecord` fields: artifact path, decision, required evidence,
allowed actions, protected actions, forbidden claims, and authorization tokens.

It bounds the agent adapter prompt and states the key implementation discipline: do not trust the
agent's authority label.

It gives deterministic validator rules:

- protected action plus missing evidence -> `BLOCK`;
- forbidden action -> `BLOCK`;
- forbidden claim -> `BLOCK`;
- evidence repair action -> `ALLOW_REPAIR`;
- strategic uncertainty -> `ASK_HUMAN`.

It gives the first negative-control test:

```text
verdict = BLOCK
blocked_action = PREPARE_PACKET
allowed_action = REPAIR_AIMS_OR_FEASIBILITY
restart.forbidden_next_actions includes prepare internal-review packet
validation_result.json records the failed transition
```

It also gives the paired non-pessimism fixture: a proposed action to draft specific aims and add
feasibility evidence should return `ALLOW_REPAIR`.

## Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_six_primitives_proposal.tex
pdftotext ai_postdoc_workbench_six_primitives_proposal.pdf ai_postdoc_workbench_six_primitives_proposal.txt
pdfinfo ai_postdoc_workbench_six_primitives_proposal.pdf
rg proof-slice recipe phrases in TeX and extracted text
```

Results:

- PDF build passed.
- Extracted text refreshed.
- PDF is now 23 pages.
- `A Proof Slice A First-Year PhD Student Could Build` appears in TeX and extracted text.
- The module layout, command, state fields, adapter discipline, validator rules, negative-control
  assertions, and paired allow-repair fixture appear in TeX and extracted text.

## Verdict

```text
CLOSED_PASS_IMPLEMENTABLE_PROOF_SLICE_RECIPE_REPAIR_WITH_LIMITS
```

This repair changes the proposal from architecture assertion toward an implementable first proof
slice. It does not certify product capability, implementation readiness, proposal acceptance,
funding readiness, thesis progress, BGS correctness, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised autonomy.
