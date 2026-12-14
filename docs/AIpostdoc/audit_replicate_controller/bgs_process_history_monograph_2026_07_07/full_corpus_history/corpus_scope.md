# BGS Process-History Corpus Scope

Date: 2026-07-07

## Scope Verdict

```text
PHASE0_CORPUS_SCOPE_DECLARED_FOR_INVENTORY_NOT_FULL_SYNTHESIS
```

This scope file defines the artifact universe for the first full-corpus
inventory pass. It does not claim the artifacts have been read or synthesized.

## Included Dedicated Roots

The following roots are included wholesale because they are dedicated BGS
evidence or process-history roots:

```text
docs/FullRealLifeCaseStudy
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28
docs/AIpostdoc/finalBGS
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07
```

## Included Filtered Roots

The following roots are included only when file paths match BGS, Boehl,
quantitative easing, or QE-BGS naming:

```text
docs/plans
docs/reviews
```

## Excluded By Default

- `.git` internals.
- Non-BGS AI-Postdoc proposal artifacts unless their path/name matches BGS.
- External repositories outside this workspace.
- Temporary runtime folders outside the repository unless already captured in
  the declared roots.

## Corpus Boundary

This is a process-history corpus. It is designed to reconstruct the BGS
replication and AI-Postdoc learning process, not to rerun every scientific
diagnostic. Runtime reruns require separate scientific/debugging plans.

## Nonclaims

This scope does not claim:

- total BGS scientific truth;
- accepted episode reconstruction;
- final monograph readiness;
- that every file in the inventory is equally important;
- that every generated runtime output should be read individually.
