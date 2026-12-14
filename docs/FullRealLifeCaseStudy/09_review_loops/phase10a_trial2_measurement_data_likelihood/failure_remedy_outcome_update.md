# Trial-2 Measurement/Data/Likelihood Failure Remedy Outcome Update

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Original Failure

The earlier data dossier had useful facts but did not fully separate final-data evidence from
production data readiness. It also had a previously corrected delimiter bug that must remain visible
as a lesson.

## Proposed Remedy

Build a narrow data/measurement package that:

- records direct final-CSV facts with semicolon parsing;
- maps CSV columns to YAML observables;
- records static script semantics;
- proves non-implications about raw-source parity and missingness;
- keeps likelihood/filter readiness blocked.

## Remedy Execution

Executed:

- source witness packet;
- notation/timing dictionary;
- hypothesis-world tree;
- proof-obligation ledger;
- reader-facing chapter package candidate;
- direct Python final-CSV parse and hash check.

## Success Parts

1. Final CSV facts are admitted as final-data witness facts.
2. The comma/semicolon parsing failure remains corrected and visible.
3. YAML observable subset versus wider final CSV is explicit.
4. Raw-source parity is blocked for the right reason.
5. Likelihood/filter readiness is blocked for explicit model/data gate reasons.

## Still Failed Or Not Promoted

1. Raw-source transform parity remains blocked.
2. Source/vintage provenance for every raw series remains incomplete.
3. Missing-data policy remains blocked despite zero final blanks.
4. Measurement covariance and solved state-space ordering remain blocked.
5. TFP data readiness remains blocked.

## Status Update

```text
chapter_package_candidate_pending_claude
```

Parent status:

```text
blocked_by_model_and_data_gates
```

## Tool-Design Lessons

- Data tooling needs a state machine: final-data witness, static-script witness, raw-source parity,
  measurement contract, likelihood readiness.
- Parsers must detect delimiters before building observable contracts.
- Extra final-CSV columns must be classified rather than silently ignored.
- Missingness policy must track fill/drop operations before final output.
