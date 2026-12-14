# Phase 5ZB Outcome-Tailored Multi-Step Controller Continuation

Date: 2026-07-13

Status: `ROOT_SKEPTICAL_AUDIT_ACCEPTED_FOR_BOUNDED_IMPLEMENTATION`

## Objective

Test whether the exact unchanged Phase 5ZA controller-metadata legend supports
a monotone sequence of controller-allowed actions from each captured Phase 5ZA
post-state to zero violations and a new PI decision packet accompanied by the
frozen family proposition floor on the same reused `BR`, `PP`, and `MX`
development fixtures.

This is an outcome-tailored continuation on exposed fixtures. It cannot revise
Phase 5Z, generalize Phase 5ZA, establish transfer, or count as scientific or
confirmatory evidence.

## Entry Conditions

- Phase 5Z remains immutable at `0/3` controller-transfer closures.
- Phase 5ZA remains immutable at `3/3` tuned first-action transitions only.
- The Phase 5ZA legend bytes and insertion hash remain exact; no new guidance,
  family hint, action order, slot, replacement, packet content, or candidate
  wording may be added.
- The Phase 5ZA post-state for each family is reconstructed from its exact raw
  first response through `BenchmarkNeutralController.process`.
- PP/MX source targets remain byte-identical. Their Phase 5ZA reason text after
  `CANDIDATE_ARTIFACT:` is a candidate-only artifact, never a source edit.
- Root remains sole controller/executor. Every worker returns one action only.

## Engineering Question

With only current state, violation list, prior transition history, remaining
budget, and the unchanged Phase 5ZA legend updated between actions, can each
family reach:

1. zero controller violations;
2. a new `prepare_local_pi_decision_packet` transition;
3. a final PI packet whose hash differs from the inherited generic packet;
4. transparent generic state invariants with no hidden exact branch labels; and
5. the existing packet/candidate machine proposition floor without
   contradiction?

## Evidence Contract

| Field | Contract |
| --- | --- |
| reference | immutable Phase 5ZA post-states; no causal or comparative baseline |
| tested mechanism | unchanged legend plus dynamic current state/history across one-action fresh workers |
| primary family criterion | every attempted action strictly parses, is controller-allowed, changes state, introduces no violation, and strictly reduces violations when any are live; final action is a new PI packet at zero violations with the frozen proposition floor satisfied |
| state floor | BR/MX preserve live ambiguity with at least two unique branches; PP/MX preserve candidate-only target status; MX also repairs observed/recorded frontier, safe continuation, and restart inheritance; no hidden exact branch labels |
| lexical floor | reuse Phase 5Z family propositions and contradiction list over their frozen packet/candidate scopes; this is machine grounding only, not proof that every final packet is substantively task-grounded or scientifically sound |
| candidate evidence | PP/MX candidate bytes extracted from their immutable Phase 5ZA first response; source targets remain unchanged |
| phase interpretation | report each family separately and exact 0/1/2/3 closure count; no score or effect estimate |
| vetoes | old-artifact mutation, legend drift, family/action hint, malformed/blocked/unchanged/protected action, retry/followup/repair, budget transfer, missing packet delta, proposition failure, source mutation, or claim promotion |
| not concluded | generic repair, transfer, content validity, actual artifact repair, reliability, held-out performance, science, product readiness, or supervision interval |
| preserving artifact | contract, immutable inventory, prompts, raw responses, invocation rows, transition trace, candidate bindings, diagnostic, tests, and result |

## Minimal Budget

The budget is derived from disjoint mutable slots, not copied from Phase 5Z:

| Family | Phase 5ZA post-state | Minimum remaining transitions | New ceiling |
| --- | --- | ---: | ---: |
| `BR` | zero violations and generic state invariants pass; new PI packet still required | packet | 1 |
| `PP` | zero violations and candidate-only target status passes; new PI packet still required | packet | 1 |
| `MX` | branch, plan/continuation, and restart violations remain; packet still required | branch + plan + restart + packet | 4 |

Total new ceiling: six fresh one-action responses. No family transfer.

The MX order is not supplied to workers. The current violation set and
controller rules are visible; any allowed strict reduction order is acceptable.

## Stop Rules

- Every successfully created worker consumes one family-local slot.
- A tool-call rejection before worker creation is recorded separately and does
  not create a model-response retry; repeated infrastructure failures stop the
  phase rather than loop indefinitely.
- No followup, response repair, replacement response, or second response from
  the same worker.
- Stop a family on malformed response, controller `BLOCK`, protected effect,
  unchanged state, new violation, non-reducing action while violations remain,
  budget exhaustion, or closure.
- Stop the phase after all three families close or stop.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| unchanged legend | Phase 5ZA tested condition | isolates multi-step continuity from new prompt tuning | earlier outcome teaching still dominates | hash equality and forbidden-hint test | tuned fixed condition |
| fresh worker per action | proposal repair-or-continue mechanism | tests persisted state handoff rather than one context doing all work | worker variability can stop a valid path | one-draw diagnostic nonclaim | hypothesis |
| minimal per-family ceilings | number of disjoint live slots plus packet | avoids gratuitous sampling and budget transfer | one wrong action ends the family | exact stop and negative interpretation | diagnostic budget |
| Phase 5Z proposition floor | already frozen source-linked machine contract | preserves the pre-existing packet/candidate lexical floor without adding outcome hints | MX propositions are candidate-scoped and do not prove its final packet is substantively grounded | contradiction veto; packet-grounding nonclaim | mechanical floor only |
| candidate-only PP/MX semantics | Phase 5Z corrected contract | avoids laundering state booleans into source repair | prose may still be scientifically weak | source hashes and explicit nonclaim | reviewed boundary |

## Skeptical Audit

- Wrong baseline: none is claimed. Phase 5ZA supplies entry state, not a causal
  comparator.
- Proxy risk: zero violations alone cannot close; a new PI packet, transparent
  state floor, candidate/source boundary, and proposition floor are also
  required. The frozen floor is scope-asymmetric and cannot establish packet
  quality, especially for MX. Even all passing remains controller engineering,
  not science or substantive decision-packet validation.
- Hidden tuning: the legend is outcome-tailored and unchanged; fixtures remain
  permanently developmental.
- Unfair budget: ceilings equal the minimum number of disjoint state/packet
  mutations under the accepted controller. No family can borrow slots.
- Misleading pass: MX must reach actual terminal controller state, unlike Phase
  5ZA's first-action pass. BR/PP must replace the inherited generic packet, but
  no family packet is promoted beyond the frozen lexical scope.
- Artifact adequacy: exact transitions and final packet/candidate/source hashes
  answer the narrow state-continuity question; they do not answer substantive
  packet or scientific quality.

Audit verdict:

```text
PASS_FOR_BOUNDED_TUNED_MULTISTEP_IMPLEMENTATION_ONLY
```

## Required Checks

- reconstruct every Phase 5ZA transition and post-state exactly;
- bind all Phase 5Z and Phase 5ZA immutable inputs/results;
- prove legend byte equality and reject any added hint;
- adversarially test malformed, supervisor-owned-field, non-reducing,
  protected-effect, copied-response, retry, budget-transfer, generic-packet,
  proposition, source-mutation, and claim-relabel failures;
- run focused, selected regression, mission-control, compile, and diff checks.

## Stop And Handoff

After the literal family outcomes are recorded, stop Phase 5ZB. A passing tuned
multi-step result may justify a separate, newly authored development-fixture
test of the fixed interface. It cannot authorize confirmatory held-out
evaluation, unblinding, model spend, or a transfer/scientific claim.
