# Phase 4A-3 Transport Contract Review Bundle

Date: 2026-07-11

Scope: read-only review of only the P4A-3 subplan and normative transport
contract. No provider/model/network action, packet freeze, authorization,
attempt, capture, current-core creation, or implementation authority was
granted.

## Round 1 Findings

The fresh Codex reviewer returned `REVISE` for two material issues:

1. the draft overclaimed that every "immediate" surplus byte must be detected,
   although TCP may segment a same-write surplus after the declared frame;
2. the response contract did not explicitly bind parse-time exception and log
   paths to fixed-code containment, despite the subplan covering stdout,
   stderr, and exception-derived artifacts.

## Visible Repairs

- The contract now distinguishes surplus bytes already co-buffered beyond the
  frame, which reject before forwarding, from separately segmented later
  bytes, which need not be detected but cannot cross the closed bridge
  direction or influence upstream.
- The response quarantine now wraps status/reason/header/body reads and
  parsing in a fixed-code containment boundary. Provider-controlled values and
  raw exception text are forbidden from stdout, stderr, logs, public
  exceptions, audits, capture sinks, child responses, and durable artifacts.
- The adversarial matrix now tests provider-controlled accessor exceptions and
  all named sinks.

## Round 2 Verdict

The same bounded reviewer reread only the patched findings and reported:

> No remaining material findings.
>
> `VERDICT: AGREE`

Review status: `AGREE_FOR_RED_BASELINE_AND_LOCAL_IMPLEMENTATION_ONLY`.

This verdict cannot authorize provider/model contact, packet freezing, P4B,
product/funding/scientific claims, or any human boundary crossing.
