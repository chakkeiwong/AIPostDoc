# M2 Workbench Product-Argument State

Date: 2026-07-19

Status: `FROZEN_BEFORE_M2_PROSE_UNCHANGED_METHOD`

## Method Transfer Declaration

M2 uses the same fields and decision logic as M1:

- live puzzle and stakes;
- competing explanations;
- evidence entering at each turn;
- reader belief before and after each turn;
- why the next turn is necessary;
- source/design assertion, local inference, and unresolved-question boundaries;
- decisive object and assumptions;
- unresolved frontier;
- next action and falsifier;
- content-preservation map.

No new writing method, schema, runtime, or PI-supplied global spine is added for
this genre.

## Reader Task

A PI or senior research-engineering reader with no repository history must be
able to decide whether the AI Postdoc Workbench is a distinct product design or
only a rules-based document generator described with internal identifiers.  The
reader must explain which recurring failure motivates it, why each capability
is necessary, what the worked trace establishes, what remains unimplemented,
and what smallest build test would falsify the product thesis.

## Live Puzzle And Stakes

AI agents can produce strong critique after a weak proposal, thesis section, or
research artifact has already advanced.  Better instructions, review rubrics,
and careful prose may improve the critique without changing which action the
agent can take next.  The product question is whether a local Workbench that
owns task state, blocks invalid transitions, forces repair of the same artifact,
scopes review, and persists the frontier solves a distinct problem.

The stake is product identity.  If the Workbench merely restates rules or
records metadata, it should not be built.  If it changes reachable actions and
survives interruption without broad restart, its components follow from the
failure rather than from a feature inventory.

## Competing Explanations At Entry

1. `better_instruction_and_review`: stronger prompts, checklists, and later
   critique are enough; a separate product is unnecessary.
2. `owned_reachability`: the system must own task and diagnostic state so an
   invalid artifact cannot advance to review or final prose.
3. `same_artifact_repair_and_scoped_release`: blocking is insufficient unless
   the failed object is repaired in place, rechecked, and reviewed only within a
   declared scope.
4. `durable_frontier`: even a correct local block is insufficient if an outage
   loses the open frontier and the next session restarts broadly.

## Belief-Update And Necessity Chain

| Turn | Reader belief before | Evidence/design object | Belief after | Why the next turn is necessary |
| --- | --- | --- | --- | --- |
| Failure boundary | The problem is weak prose or weak agent judgment. | The recurring failure is temporal: good critique arrives after advancement.  A document generator can state rules without controlling the next action. | The product must change reachability, not merely improve wording. | A concrete state transition is needed to show what “change reachability” means. |
| Blocking transition | A red warning or checklist failure is enough. | A task contract defines reader, target, and forbidden claims; a diagnostic produces a blocking verdict; review and final prose are unreachable. | The Workbench has a distinct product thesis only if the forbidden transition is enforced. | Blocking can still become governance theater unless it names and repairs the same failed object. |
| Same-artifact repair and scoped review | Once blocked, any improved replacement or favorable review can advance. | `DR-V5-001@v1` lacks three lineage fields; `DR-V5-001@v2` adds them; a second verdict passes; review authority covers the trace package only. | Repair, rerun, and review must bind to object identity, version, and scope. | The successful state is still fragile if interruption loses which object and action remain open. |
| Persistence and resume | A reset memo or narrative summary can restore the work. | The manifest, append-only event log, versioned objects, and open `FrontierItem` restore the same blocked/allowed action after an outage. | Durable frontier state, not prose memory, is the claimed restart advantage. | The product can now be reduced to a minimum build path and falsifiable tests rather than a broad platform. |

## Decisive Design Objects

| Object | Role | Required reader explanation | Boundary |
| --- | --- | --- | --- |
| `ObjectiveContract` | freezes task, reader, target, and forbidden claims | It defines what must be judged before later prose can be reached. | design object only; not implemented. |
| blocking `StepVerdict` | enforces forbidden transitions | A successful diagnostic call can correctly return a blocking result; API success is not artifact success. | acceptance fixture only; not executed. |
| `DefectResponse` v1 to v2 | same-artifact repair | The repair preserves object identity and records a versioned correction rather than substituting a new narrative. | fixture relation only. |
| scoped `ReviewEvent` | limits what approval means | Acceptance of the trace package cannot certify implementation or production readiness. | design rule only. |
| `FrontierItem` plus event log | restart continuity | Resume must return the same open work and blocked action, not reconstruct a broad task from prose. | persistence design only; no outage test executed. |

## Design Assertion And Inference Boundary

Design assertions preserved from the source:

- the intended user is a PI or senior researcher supervising AI agents across
  long research and writing projects;
- the MVP is a local command-line/library Workbench for one active project;
- the trace contains task admission, defect creation, blocking evaluation,
  same-artifact repair, passing reevaluation, scoped review, frontier recording,
  and resume;
- the first function and test are
  `contracts.py::admit_task(payload) -> ObjectiveContract` and
  `tests/test_contracts.py::test_admit_task_blocks_forbidden_target`;
- web UI, multi-user auth, database backend, orchestration service,
  theorem/model correctness, automatic correction, and production deployment
  are outside the first slice.

Local product inferences:

- the components are justified only insofar as they block a named failure in
  the belief-update chain;
- the forbidden transition, not the vocabulary or schema volume, distinguishes
  the Workbench from a rules-based document generator;
- same-artifact versioning and scoped review prevent a favorable narrative from
  laundering a failed object;
- durable resume is a separate product claim from local blocking.

Unresolved questions:

- no PATH-A code or acceptance tests exist;
- the trace and EVAL rows are fixtures, not executed behavior;
- no user study or direct baseline comparison establishes that the Workbench is
  more useful than direct Codex plus lightweight state files;
- implementation cost, failure recovery, and actual panel approval are unknown;
- the internal 80 percent approval estimate comes from a deterministic rubric,
  not an external panel.

## Content-Preservation Map

| Original unit | M2 destination | Preservation requirement |
| --- | --- | --- |
| Abstract, reader contract, product, user, pain | opening puzzle and failure turn | preserve target user, requested approval, scope, and the distinction from repository history. |
| Workflow and document-generator distinction | reachability turn | preserve allowed/blocked actions, same-artifact repair, rerun, scoped review, and product thesis. |
| MVP, non-MVP, first build path | necessity-derived MVP | preserve every included/excluded component and both acceptance-test intentions. |
| Worked trace command table | support trace after the product argument | preserve all eight steps, IDs, outputs, allowed actions, and blocked actions; repair the overlapping table interface. |
| Before/after state and API examples | same-artifact repair evidence | preserve exact payload fields, response, and invalid-version failure. |
| Persistence and EVAL fixtures | restart and falsifier evidence | preserve all paths, event range, EVAL-01, EVAL-07, and their status as unexecuted fixtures. |
| Builder start packet and nonclaims | product action and boundary | preserve first function/test, sequence, exclusions, and every readiness/nonimplementation nonclaim. |
| Approval probability and risks | risk section, not proof | preserve 80 percent internal estimate and named rejection risks while preventing it from certifying approval. |
| Evidence archive | closing provenance boundary | preserve zero credit for archive completeness unless it changes a product decision or build object. |

The separate M2 artifact may reorganize and explain the material.  It may not
delete identifiers, fixtures, exclusions, or nonclaims merely to shorten the
proposal.

## Product Action And Falsifier

The next product action, if separately authorized, is the smallest local
vertical slice:

1. implement `admit_task` and the forbidden-target test;
2. implement one versioned `DefectResponse` and blocking `StepVerdict`;
3. prove that review/final prose are unreachable before repair and rerun;
4. persist one `FrontierItem` and prove fresh-process resume returns the same
   open object and blocked action.

The product thesis fails if a rules-based document generator or direct Codex
with the same lightweight files reproduces those enforced transitions and
restart behavior with less complexity; if blocked states can still route review
or final prose; if repair substitutes a new object without lineage; or if resume
reconstructs a broad task instead of the same frontier.

## Frozen M2 Vetoes

- the method is redesigned for product prose;
- the PI supplies the global section order or argument spine after this freeze;
- component names or trace IDs become the load-bearing opening path;
- the broken longtable is retained as evidence completeness;
- the internal approval probability is treated as actual approval evidence;
- fixtures are described as implemented or executed behavior;
- a favorable review is allowed to certify code existence or readiness;
- content is deleted to make the proposal shorter;
- M2 is passed by compilation, typography, or this sidecar without a reader-
  facing TeX/PDF delta.
