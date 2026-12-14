# Phase 3 Subplan Review Bundle

Date: 2026-07-11

Target: `subplans/phase_03_g1_restart_and_negative_controls.md`

Reviewer role: read-only skeptical developer. No edits, model/network calls,
runtime experiments, or execution authority.

Review questions:

1. Can G1-08 pass from a caller boolean, direct child invocation, PID field, or
   stored report without actual fixed-command supervisor/child execution?
2. Does the child recompute the current protected gate and restart boundary
   from live disk and strict persisted state rather than echoing stored claims?
3. Are nonce, argv, process relation, stdout, exit/stderr, input hashes, and
   evidence manifest sufficient for this bounded local engineering proof?
4. Do negative controls cover replay, forgery, tampered Phase 2 evidence,
   synthesized observations, all-BLOCK/missing-delta false passes, source
   mutation, and protected-output creation?
5. Does Phase 3 stop cleanly at the Phase 4 model-worker authorization boundary
   without implying G2 or product evidence?

Return material findings with exact file/line references and one verdict:
`AGREE`, `REVISE`, or `BLOCK`.

## Round 1 Verdict And Repair

Verdict: `REVISE`.

Repairs applied:

- declared the live supervisor-owned `Popen` transcript as the bounded root of
  trust and explicitly excluded coherent privileged post-launch rewriting of all
  mutable evidence;
- required reported child PID to equal supervisor-observed `Popen.pid`;
- defined exact Phase 2 pre-launch/child/post-exit/later-validator temporal hash
  equality;
- required final G1 validation to derive G1-08 from raw transcript and semantic
  fields while rejecting self-certification flags.

## Round 2 Verdict

Verdict: `AGREE`.

No remaining material false-pass or feasibility contradiction was found. The
reviewer confirmed the bounded live transcript root, PID equality, temporal
hash binding, raw-field G1-08 derivation, and self-certification rejection.
