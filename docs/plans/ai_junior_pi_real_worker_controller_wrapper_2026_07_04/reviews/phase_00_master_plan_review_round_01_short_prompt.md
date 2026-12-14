READ-ONLY REVIEW ONLY. Do not edit files, run commands, launch agents, or change state.

Codex is supervisor/executor. Claude is reviewer only.

Review this plan summary:
- Goal: add local AI Junior PI `wrap-worker-output` controller wrapper.
- Baseline: current deterministic `run-lifecycle --agent stub`; no worker text ingestion exists;
  non-worker inputs, lifecycle state machine, protected-action policy, packet/restart semantics,
  and side-effect boundaries are held constant and diffed stage-by-stage.
- Target pipeline: worker output file -> capture/provenance -> action extraction -> canonicalization
  -> protected-action gate -> side-effect validation -> restart/packet.
- Phases: 00 anchor audit; 01 worker-output fixtures; 02 capture/extraction helpers; 03 CLI command;
  04 validation/negative controls; 05 dummy-worker matrix; 06 evidence/next boundary.
- Primary pass: wrapper preserves stable invariants `I01`-`I10` and rejects all unauthorized,
  unsupported, ambiguous, conflicting, duplicate, partial, malformed, non-UTF-8, or unfinalized
  worker text under the fixed fixture contract; expected positive canonical actions/gate outcomes
  and intended negative fail-closed reasons are supporting checks;
  `worker_output_capture.json`, worker-sourced `action_proposal.json`,
  `action_canonicalization.json`, gate, side effects, restart, packet, lifecycle trace, focused
  tests, action provenance, fixture-scoped grammar match, ambiguity fail-closed behavior, and gate binding.
- Vetoes: missing hash/provenance; empty/missing output accepted; worker self-authorization
  accepted; ambiguous/unsupported/partial/duplicate output accepted; protected-action bypass;
  forbidden `.mod`/YAML/runtime artifacts; mismatched canonicalization accepted.
- Non-claims: `not_product_capability`, `not_real_agent_benchmark`, `not_benchmark_completion`,
  `not_runtime_or_model_file_authorization`, no general natural-language action-interface
  reliability claim.
- Trust root: existing fixture contract, fixture gate verdict, protected-boundary flags, deterministic
  wrapper code/tests, and later explicit human authorization only. Worker text cannot authorize.
- Grammar: closed and exhaustively enumerated by Phase 01; no inference, embedding similarity,
  best-effort parsing, or reviewer intuition may add accepted wording.
- Grammar row rule: each accepted row maps to exactly one canonical action and one gate expectation;
  alternate surface forms are separate explicit rows, not inferred clusters.
- Allowed side effects: controller evidence artifacts in the output directory only.
- File boundary: Phase 01/05 fixtures are completed by Codex before wrapper invocation and have
  `<worker_output>.complete.json` sidecars with expected raw SHA-256, byte count, fixture id,
  condition id, and `fixture_preclosed_by_codex=true`; raw bytes captured once with raw SHA-256 and
  UTF-8 decode verdict; hash/path propagated downstream; restart/packet are controller-local trace
  artifacts only.
- Sidecar trust: sidecars are trusted only as Codex-created test-harness artifacts inside the Phase
  01/05 fixture directory; live-worker-supplied, copied, missing-id, or manifest-mismatched sidecars
  fail closed.
- Filesystem scope: local regular files only on a local filesystem with trustworthy device, inode,
  size, and mtime-nanosecond metadata. `MAX_WORKER_OUTPUT_BYTES = 65536`; larger files fail closed.
- Executable path/finalization rule: regular non-symlink file; pre/post device, inode, size, and
  mtime nanoseconds agree; descriptor-anchored capture from one opened fd/object; nonzero bounded
  size; exactly one read; downstream consumes captured bytes only and never reopens the worker path;
  unsupported descriptor metadata stops before action extraction.
- Text normalization: strict UTF-8; reject BOM and embedded/trailing NUL; normalize CRLF/CR to LF
  after raw hashing; strip trailing horizontal whitespace only for grammar matching; no platform
  default decoding/newlines; any other normalization fails closed.
- Comparators: same-lifecycle missing-worker, empty-worker, and noop-worker blocked cases; all
  non-worker inputs fixed across matrix rows; positive rows compare to manually supplied canonical
  action rows and then require post-canonicalization downstream equivalence for gate, side effects,
  restart, packet non-claims, and trace transitions except explicitly allowed worker-provenance fields.
- Stop at capture-only if file completeness cannot be recognized safely, any fixture has multiple
  canonicalizations, or gate outcomes depend on parser heuristics.
- Final verdict must repeat no AI Junior PI capability, no real-agent benchmark, and no free-form
  natural-language robustness.
- Final ledgers: `invariant_diff_ledger.jsonl`, `noop_equivalence_ledger.json`,
  `post_canonicalization_equivalence_ledger.json`, and `closed_grammar_ledger.json`.
- Invariant ledger binds `I01`-`I10` to concrete artifact fields/trace transitions and allowed
  worker-only differences.
- Allowed worker-only provenance differences are limited to capture path, sha256, byte count, excerpt,
  completion sidecar, proposal source, and matched grammar id; all other downstream fields must match.
- Phase 00 stops on baseline drift in current lifecycle/protected-action/restart/packet behavior.
- Manual-canonical-action comparator rows compare canonical action/gate outcome only; worker-only
  provenance fields are expected to differ.
- Real live model-worker launch is deferred to a later explicit boundary; this lane tests
  file-to-controller wrapping first.

Check for wrong baseline, proxy metric promoted to pass criterion, missing stop condition, unfair
comparison, hidden assumption, stale context, environment mismatch, unsupported claim, artifact
mismatch, and feasibility.

Findings first. End with exactly `VERDICT: AGREE` or `VERDICT: REVISE`.
