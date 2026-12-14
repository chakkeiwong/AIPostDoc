# Phase 5C Exploratory Artifact Review R2-R3

Date: 2026-07-13

Reviewer: fresh Codex collaboration agent, read-only, `fork_turns=none`

## R2 Verdict

`REVISE`

The reviewer found three concrete integrity defects:

1. coordinated edits to both the causal contract and mechanism matrix could
   replace all family-specific signals with generic PI-packet actions;
2. PP and MX target checks used sentinel substrings rather than the complete
   supplied target body, so truncated task targets could pass; and
3. one PP interpretation referred to mutable interpreter state without a
   matching captured issue-16 excerpt.

The reviewer found the earlier R1 chronology, public-prompt, PP-target, and
scope repairs otherwise substantive. In particular, MX was a coherent
post-acceptance audit rather than a rewind, and the suite remained explicitly
instruction-following, non-blinded, and developmental.

## Visible Repair

- Pinned the canonical JSON SHA-256 of `mechanism_causal_contract.json` inside
  the validator and added a coordinated contract-plus-matrix laundering test.
- Replaced PP's four-sentence target capture with the complete historical
  extract.
- Parsed and whitespace-normalized the complete PP and MX supplied target
  bodies and compared them against their bound target artifacts. PP is also
  compared against its complete capture.
- Added independent PP and MX truncation controls.
- Removed the unsupported mutable-interpreter-state clause.

Focused checks after repair: `35 passed`; all source, capture, and embedded
text hashes matched; the live validator accepted 4 sources, 20 anchors, 17
causal rows, and 30 actions.

## R3 Verdict

`AGREE`

The reviewer independently confirmed:

- the canonical causal digest is enforced and the coordinated laundering test
  fails closed;
- PP target, PP capture, PP task, MX target, and MX task bodies match in full
  after normalization;
- PP and MX truncation controls fail on full-body mismatch;
- the unsupported PP interpretation is absent;
- the relevant combined suites pass `81` tests; and
- the live result retains `held_out=false`, zero model actions, no comparative
  score, and the full non-claim boundary.

No material finding remained in the focused R3 scope. This review supports
Phase 5C only at open development controller-engineering evidence. It is not
authority or evidence for model behavior, prose quality, comparison, G4,
product readiness, funding readiness, or scientific truth.
