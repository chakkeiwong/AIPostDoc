# MS04 Source Equation Inventory Round 01 Codex Response

Claude issued a valid narrow rejection of MS04.

Rejected micro-step:

```text
MS04_source_equation_inventory
```

Issue:

```text
Rows BGS-SEQ-010 through BGS-SEQ-018 use weak no-code wording rather than explicit
benchmark-lane no-code/no-run/cited-not-run caveats.
```

Patch plan:

- update only `bgs_source_equation_inventory.md`;
- preserve benchmark/inherited IDs, source locations, notation IDs, derivation obligations, row
  roles, and extension gap IDs;
- replace weak code-caveat phrases on `BGS-SEQ-010` through `BGS-SEQ-018` with explicit
  benchmark-lane no-code/no-run/cited-not-run caveats;
- rerun MS04 review within the five-round budget.

Boundaries preserved:

- no foundation prose;
- no Snapshot 08 prose;
- no BGS correctness claim;
- no local executable baseline claim;
- no AI-PostDoc product-capability claim.
