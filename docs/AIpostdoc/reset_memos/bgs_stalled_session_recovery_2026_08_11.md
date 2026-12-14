# BGS Stalled Session Recovery

Date: 2026-08-11

## Recovered State

The stalled saved thread is
`019fd043-4309-76a2-8f12-ab3f9f145df7`, not the current thread and not the
many older sessions sharing the auto-generated title `Respond to greeting`.
The unique page-163 diagnosis and the user's `are you stuck?` message identify
it. The prior recovery goal belongs to thread
`019fc2ec-431e-7e52-9aef-02b97c3fe438` and is correctly marked blocked after
repeated concurrent writes to the same review namespace.

No duplicate BGS/Codex writer was alive at recovery time. The last durable
transition-audit checkpoint was packet 029, through PDF page 174, with page
175 next. The canonical 532-page TeX/PDF and the audit packets remain in the
worktree.

## Why The Process Stalled

The process failure had five causes:

1. A 24-hour continuation objective promoted page-ledger completion into the
   practical goal even though the user needed a rewritten PDF.
2. The workflow imposed one-page render, diagnosis, sidecar edit, and validation
   overhead across a 532-page manuscript, so it consumed hundreds of millions
   of model tokens while advancing slowly.
3. The evidence contract lacked a useful stop condition tied to a TeX/PDF
   delta; audit rows could accumulate indefinitely before repair began.
4. Multiple sessions wrote the same `restart_v7` review files, causing valid
   collision stops and contradictory checkpoints.
5. Recovery by generic session title was ambiguous because many unrelated
   threads were named `Respond to greeting`.

The mathematics was not the blocker. The workflow was wrong for the objective,
and concurrent writers made that workflow unsafe.

## Recovery Rules

Subsequent BGS work must use:

- exact session IDs and unique transcript evidence for recovery;
- one active writer per manuscript/review namespace;
- immutable baseline copies in `/tmp` and explicit pre/post hashes;
- semantic blocks with a concrete reader defect, authorized TeX edit, isolated
  rebuild, rendered-page inspection, and result record;
- unchanged equation/label/source inventories as hard vetoes;
- a mandatory reader-facing TeX/PDF delta before claiming progress;
- no claim that packet, ledger, validator, or page-count completion establishes
  readability;
- independent human reading still pending after author-side repair.

The first recovered block applied these rules to the repeated scalar route and
completed a verified TeX/PDF repair. Its result is
`docs/AIpostdoc/results/bgs_scalar_to_vector_route_bounded_repair_result_2026_08_11.md`.
