# V27 Failure-Mode Preflight

Date: 2026-07-08

Baseline checkpoint:

```text
V26_ACCEPTED_AS_CURRENT_CHECKPOINT_WITH_LONGFORM_COMPLETENESS_LIMIT
```

New critique accepted:

```text
V26_DESIGN_PART_TOO_HANDWAVY_AND_UNDER_ANALYSED
```

Failure register:

```text
docs/AIpostdoc/audit_replicate_controller/failure_mode_register.md
```

## Preflight Verdict

```text
PASS_TO_WRITE_V27_WITH_DESIGN_TRACEABILITY_GATE
```

## Why V27 Is Needed

V26 repaired the V25 structural failure, but it did not fully repair the design
failure. Its design chapters name reasonable controller objects, but too often
the chain is compressed:

```text
observed failure -> proposed object
```

V27 must expand that chain:

```text
observed failure -> root cause -> recurring pattern -> invariant
-> implementation contract -> validator -> kill test -> residual risk
```

## Failure-Mode Checks

| Failure mode | V27 vulnerability | Required prevention in V27 |
| --- | --- | --- |
| FM01 early stop | Stop after register or PDF. | Phase result must require traceability/readback before close. |
| FM02 checkpoint mistaken for completion | Call V27 final memoir. | Nonclaim: V27 is design repair checkpoint, not final 100--200 page book. |
| FM03 artifact/PDF as substance | Treat build as repair. | Objective-delta audit must name body design changes. |
| FM04 governance without execution | Add more rules only. | Each design mechanism must become state/artifact/check/test. |
| FM05 slogan without mechanism | Repeat V26 weakness. | Mechanism traceability audit is hard gate. |
| FM06 foundation skipped | Design foundation gate abstractly. | Include BGS code-first episode and foundation object contract. |
| FM07 exact blocker endpoint | Design no-claim closure. | Include best-reconstruction engine and Appendix I--L example. |
| FM08 proxy promotion | Design validation ladder too vaguely. | Include evidence-class ledger and veto-first bridge rules. |
| FM09 review as truth | Cite readback too generously. | Include review-scope ledger and ordinary-reader veto. |
| FM10 enumeration as absorption | Claim full corpus learning. | State bounded corpus reading and coverage-audit limits. |
| FM11 report as governance | Keep design in sidecars only. | Rendered V27 body must teach mechanisms in prose. |
| FM12 boundary as paralysis | Overblock protected actions. | Pair protected gate with safe-next-node and no-run route. |
| FM13 V26 pass mistaken for design repair | Hide current failure. | V27 prologue and result must name V26's design limit. |
| FM14 scaffold as product | Overclaim CLI surfaces. | Nonclaim local substrate vs product readiness. |

## V27 Acceptance Contract

V27 may pass only if:

1. The failure register exists and includes V26 as a failure case.
2. The V27 design part includes major mechanisms with:
   - source failure;
   - root cause;
   - invariant;
   - implementation contract;
   - validator;
   - kill test;
   - BGS worked example;
   - residual risk.
3. The traceability audit verifies these elements in the V27 body.
4. PDF build and text extraction pass.
5. Objective-delta audit against V26 confirms design-body change.
6. Rendered readback accepts V27 as a stronger design checkpoint with limits.

## Stop Boundary

Invalid stops:

- failure register only;
- preflight only;
- V27 PDF build only;
- test pass while design chapters remain shallow.

Valid stop:

- V27 checkpoint accepted with explicit longform/product/scientific nonclaims;
- or V27 failed with exact next repair frontier.
