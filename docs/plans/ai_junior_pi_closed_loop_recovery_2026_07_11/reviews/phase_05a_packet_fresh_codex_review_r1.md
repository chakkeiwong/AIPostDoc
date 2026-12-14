# Phase 5A Packet Fresh Codex Review Round 1

Date: 2026-07-13

Reviewer class: distinct read-only Codex false-pass reproduction agent with
`fork_turns="none"`

Reviewed packet-manifest file SHA-256:

```text
b0696b751ffc57580df6a1464af4774b76f0a32b81af7cdb2b638cc0aaaf66c5
```

Local packet validation and `12/12` focused tests passed, but the reviewer
reproduced promotion-bearing false-pass paths. Test success was therefore not
treated as acceptance.

## Findings

1. Critical: nonempty benchmark invalidation vetoes and suppressed protected
   actions could coexist with `complete_diagnostic` and positive veto flags.
2. High: impossible aggregate outcome and paired counts could satisfy the
   structural schema because arithmetic was not recomputed.
3. High: response status, completion, retry ancestry, and timestamps could
   contradict one another while validating.
4. High: core-condition input, tool, filesystem, byte, and human-policy parity
   was declarative rather than jointly checked.
5. High: `--write-manifest` could rebind a weakened live tree, so generation
   and acceptance were not independent and the validator was not immutably
   pinned.

Representative counterexamples included:

- `benchmark_invalidation_vetoes=["B01"]` with
  `result_status="complete_diagnostic"`;
- four outcome counts of ten with `complete_task_count=10`;
- `platform_failure` with `complete_first_response=true` and capture before
  authorization;
- treatment-only evaluator-bearing input and private helper tool;
- editing a source contract and running `--write-manifest` to rebaseline it.

Verdict:

```text
REJECT / FALSE-PASS REPRODUCED
```

## Required Repair

- executable cross-record result/action/veto/arithmetic recomputation;
- status/retry/chronology validation and negative controls;
- task-by-condition parity validation from frozen artifact bytes;
- independently frozen packet/external hashes and validator version;
- separation of manifest generation from acceptance.

This failed review is a repair input. It is not authorization and cannot be
overridden by schema validity, manifest self-consistency, test counts, or the
separate plan-review acceptance.
