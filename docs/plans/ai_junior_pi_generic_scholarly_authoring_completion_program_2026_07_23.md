# Generic Scholarly Authoring Completion Program

Date: 2026-07-23
Status: `SKEPTICAL_PREFLIGHT_PASSED_READY_FOR_EXECUTION`

## Objective

Improve AI Junior PI's reusable behavior on long scholarly documents. The
current industry-DSGE report is a regression fixture only. The program must not
contain its topic terms, source names, section names, page numbers, or
mechanism assumptions.

The target capability is:

```text
complete rendered document
-> ordered reader-state diagnosis
-> content-preserving argument repair
-> equation/interface review
-> full-document regression
```

The program must produce a better candidate artifact while refusing to equate
coverage, compilation, or local prose improvement with whole-document
readability.

## Gaps To Handle

1. The existing hierarchy manifest exposes unresolved work but does not provide
   an executable ordered frontier with the local context needed to perform the
   work.
2. A local repair can be made without recording which preceding reader state,
   parent argument, and following question it serves.
3. Long source-role paragraphs can carry several belief updates before the
   reader sees the causal synthesis.
4. Equation displays are inventoried but their exposition obligations are not
   operationally routed.
5. Surface candidates can remain unclassified while the author reports a
   finished artifact.
6. A candidate can have a real body delta while still lacking evidence that the
   same standard was applied in document order.

## Program Contract

Implement one topic-neutral program:

```text
scripts/scholarly_authoring_program.py
```

It has four commands:

```text
frontier --manifest FILE --output FILE
validate --manifest FILE --baseline-tex FILE --candidate-tex FILE
delta --baseline-tex FILE --candidate-tex FILE --output FILE
surface --tex FILE --pdf FILE --output FILE
```

### `frontier`

Reads the existing structural manifest and emits one ordered work packet. The
packet must identify:

- the first unresolved document, Part, argument, support, equation, density,
  global-audit, or regression obligation;
- its actual parent and page/source anchors;
- the immediately preceding and following argument nodes;
- the prior entry belief, open question, contribution, exit question, and next
  question fields that must be written from the rendered artifact;
- equation exposition fields when the active node owns a display; and
- a no-edit diagnosis boundary.

It must never invent semantic judgments or advance past an earlier unresolved
node.

### `validate`

Checks the existing hierarchical manifest and adds completion-specific vetoes:

- current TeX/PDF hashes and bound baseline;
- nonempty reader-facing delta explanation;
- ordered frontier completion, with no later unit complete while an earlier
  unit is unresolved;
- each repaired unit has a rendered evidence anchor and a before/after reader
  state;
- density dispositions preserve content or name a reader route;
- surface candidates have a disposition;
- no independent-reader or PI claim can be authored by the program; and
- no fixture vocabulary appears in the program source.

Validation is process evidence only. It does not score prose or certify
mathematical truth, source truth, readability, or pleasure in reading.

### `delta`

Computes the body hash and a content-preservation summary from the bound TeX
files. It must reject self-reported deltas and distinguish added reader prose,
deleted source material, changed equations, and changed bibliography/source
qualifications. It does not decide whether an edit is good.

### `surface`

Runs deterministic rendered-interface checks and records inspection candidates
for long sentences, repeated words, punctuation, unlabeled displays, and stale
references. Candidates require human disposition; they cannot be promoted to
readability scores.

## Execution Protocol

```text
freeze M17 hashes and baseline
-> run frontier without editing
-> inspect the active rendered context
-> write a unit-specific diagnosis
-> edit only after diagnosis
-> compile M18
-> run delta and surface checks
-> record the repair and regression evidence
-> stop at independent-reader and PI boundaries
```

For this fixture execution, the frontier will nominate the dense synthesis
interfaces and mechanism-bearing equation interfaces without deleting any
technical source material. The candidate will be labeled a regression artifact,
not an accepted R1 survey.

## Skeptical Plan Audit

### Baseline

The baseline is the actual bound M17 TeX, not a short synthesis, a stale M16
copy, or a page-count proxy. The candidate must retain all source-rich material
unless a human explicitly authorizes a scholarly disposition.

### Proxy and promotion risks

Page count, heading count, equation count, surface warning count, and a passing
validator are diagnostics only. No readability score or automatic acceptance
exists. The program may report `process_complete` only when the evidence fields
are complete; it may not report `readable` or `R1 accepted`.

### Hidden assumptions

The default reader is a prepared scholarly reader. Each target document must
state its own prerequisites, purpose, answer target, and claim boundary. No
topic-specific reader assumptions are embedded in the code.

### Stop conditions

Compilation failure, stale hashes, source/math contradiction, deleted content,
or an out-of-order edit stops the candidate. Ordinary prose confusion remains
an explicit repair trigger or unresolved disposition, not a reason to abandon
the research direction.

### Context and drift

The frontier packet binds the active node to its actual parent and adjacent
argument nodes. The validator rejects later-unit completion while an earlier
unit remains unresolved. This controls drift without creating a controller,
worker protocol, token quota, or new governance ladder.

### Genericity

The implementation and tests must not contain current-topic vocabulary. A
generic density detector may identify source-role paragraphs by structural
features, but it may not identify a particular paper, mechanism, or section.

### Artifact relevance

The execution must produce a compiled M18 TeX/PDF with a real body delta. A
manifest-only result is a failed execution. The result note must state exactly
which reader-facing material changed and which whole-document obligations remain
open.

## Acceptance Boundary

The program implementation is accepted at the engineering level only if tests
reject skipped or out-of-order frontier work, self-reported body changes,
deleted source material, stale hashes, unresolved density/interface candidates,
and topic leakage.

The M18 fixture result is accepted only as developmental regression evidence:

```text
generic program executed
M18 candidate produced and rendered
R1 whole-document acceptance pending
```

Independent-reader and PI decisions remain outside the program and outside this
execution.
