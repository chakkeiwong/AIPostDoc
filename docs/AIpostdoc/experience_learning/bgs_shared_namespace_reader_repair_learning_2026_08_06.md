# Experience Learning: Shared BGS Reader-Audit Namespace

Artifact class: `controller_learning_record`

## Trigger

The saved session in
`/home/chakwong/.codex/attachments/fac28801-61ab-48d3-948f-328cb9956280/pasted-text.txt`
shows a whole-document reviewer validating `restart_v7` page carry states while
another process edited the same page and exit-state files. The reviewer stopped
correctly, but repeated shared writes turned the task into an administrative
deadlock. The colleague's later reader feedback supplied a safe bounded route
that did not require resuming that mutable namespace.

## Fresh Observation

The fresh reader could understand individual paragraphs and examples, but not
why related sections followed. Captions looked like body paragraphs and carried
important interpretations. The saved reviewer could not establish a stable
checkpoint because another writer changed the same files during validation.

## Agent-Behavior Cause

- Failure class: `execution_error`, `review_order_error`, and
  `stale_or_wrong_plan_surface`.
- Cause: a whole-document repair used a shared mutable review namespace without
  an exclusive owner, immutable checkpoint handoff, or isolated successor. The
  process treated the next page as the frontier even though the authoritative
  state was moving.
- Why the current process allowed it: the prior workflow protected against
  overwriting a changed file, but did not make namespace ownership and successor
  creation a precondition before whole-document continuation.

## Reusable Lesson

When a rendered audit or review namespace has concurrent writers, stop all
writes to that namespace, preserve the last validated state, and do not wait for
administrative convergence. Create an isolated successor bound to a frozen
baseline and repair the smallest reader-facing slice that can answer the human
feedback. Whole-document continuation requires explicit ownership or an
immutable checkpoint handoff.

This generalizes to any page ledger, section review, evidence packet, or
multi-agent artifact. It does not apply to ordinary independent files or to a
single owner working in a private successor namespace.

## Installation

- Target controller surface: existing AI-PostDoc skill plus regression fixture.
- Newly patched: `docs/AIpostdoc/skills/ai_postdoc/SKILL.md` now installs the
  reader-journey construction method; the fixture file adds Fixture 6 for shared
  namespace safe-stop deadlock.
- No new runtime, schema, or controller was created.
- Installation check: `ai_postdoc/SKILL.md`, the existing experience-learning
  templates, and the regression-fixture catalog were inspected.
- Local action authorization: pass after installation; the r2 repair was run in
  `*_successor_r2_2026_08_06` namespaces, not `restart_v7` or the protected
  August 1/2 trees.

## Regression Contract

Future review tooling or agent runs must reject a shared mutable namespace when
there is no exclusive owner, require a successor namespace for continued edits,
and distinguish an administrative concurrency stop from a scientific
continuation veto. A bounded successor may proceed with independent safe work,
but cannot inherit whole-document acceptance.

## Non-Claims

This record does not certify BGS correctness, readability acceptance, exact
replication, product readiness, or safe multi-agent autonomy. It records a
process lesson and its installation only.

## Learning Verdict

`PATCH_PROCESS_CODE`

The installed skill and regression fixture are the smallest process-code delta
needed by the observed failure. A new runtime or shared-worktree controller is
not justified by this single case.

Next frontier: fresh independent-reader review of the r2 opening/Chapter 1
slice, then a human decision on whether to extend the construction method.
