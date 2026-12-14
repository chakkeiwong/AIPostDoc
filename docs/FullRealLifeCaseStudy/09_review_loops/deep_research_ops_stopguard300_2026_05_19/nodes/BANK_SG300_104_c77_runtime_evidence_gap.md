# BANK-SG300-104: C.77 Runtime Evidence Gap

Date: 2026-05-20
Operation id: `OP-104`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-02`
Primary node: `BANK-SG300-C77`
Target chapter: Banking mechanism
Review target: `node_execution`

## Gap

The current safe scope does not run pydsge or external replication code. Therefore it cannot inspect
whether the YAML aggregate C.77 line is an intentional runtime shortcut, a source-generation
artifact, or a bug.

## What Would Close The Gap

- pydsge model expansion showing substitutions from bank-held to aggregate assets;
- source-generation code or author comment explaining the aggregate variables;
- runtime trace proving closure restrictions hold under declared conditions;
- failing that, an implementation test showing the aggregate world changes model behavior relative
  to the bank-held world.

## Claim Delta

C.77 is promoted from vague runtime uncertainty to a precise runtime-evidence gap. It remains a live
branch for future implementation/testing work, not a terminal blocker.
