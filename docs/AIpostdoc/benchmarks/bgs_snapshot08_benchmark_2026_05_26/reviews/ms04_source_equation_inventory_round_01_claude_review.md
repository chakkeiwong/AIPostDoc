# MS04 Source Equation Inventory Round 01 Claude Review

Target class: `bgs_benchmark_micro_step_review`

Verdict:

```text
REJECT
```

Certification scope:

```text
MS04_source_equation_inventory_only
```

Valid rejection summary:

- rows `BGS-SEQ-010` through `BGS-SEQ-018` use weak code-caveat wording such as
  "no inspected Sims-Wu code" or "no inspected SW code";
- the MS04 contract requires benchmark code-block IDs or explicit benchmark-lane no-code/no-run
  caveat text;
- those extension rows must explicitly state that no benchmark code-block witness is available,
  the row is supported only by cited source witness, and the row does not certify local execution
  or executable alignment.

Accepted partial findings:

- MS04 contract exists and states output, diagnostics, and non-claims;
- benchmark equation IDs `BGS-SEQ-001` through `BGS-SEQ-024` are stable;
- inherited source-equation IDs `SEQ-001` through `SEQ-024` are preserved;
- rows map to benchmark source IDs and `BGS-PF-001`;
- exact source locations are present;
- notation IDs and derivation obligation IDs are present;
- primary-core, extension, and project-mapping rows remain separated;
- authority boundary and prose blocker are stated;
- next safe frontier remains MS05 notation contract after repair and acceptance.

Required patch:

```text
Patch BGS-SEQ-010 through BGS-SEQ-018 in bgs_source_equation_inventory.md so each row explicitly
records no benchmark code-block witness, cited-source-only support, no-run/cited-not-run caveat,
and no local execution or executable-alignment certification.
```
