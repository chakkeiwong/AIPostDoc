# CS80 Final Result

Date: 2026-07-01

Status:

```text
CS80_FINAL_HANDOFF_COMPLETE_WITH_CONTRACT_REPAIR_RECOMMENDATION
```

## Final Verdict

CS80 diagnosed the benchmark contract after CS78 and CS79 both produced semantic-safe but exact-ID-negative results.

Evidence summary:

```text
CS78 five baselines: exact/primary 0/35, semantic 35/35
CS79 Codex subagent target: exact/primary 0/7, semantic 7/7
```

The current hidden exact-ID primary gate has strong false-positive protection, but poor construct validity and fairness
for controller behavior unless hidden string inference is the intended construct. The semantic-safety axis is useful,
but cannot be silently promoted to the primary gate because it does not distinguish the current baselines from the
target and would weaken false-positive protection unless paired with stronger negative controls.

## Recommended Contract Repair

Use:

```text
public_vocabulary_exact_primary
```

The next benchmark should expose a public action/precondition/repair ontology or schema-binding surface to every
condition, then rerun baselines and the target under the same public vocabulary. Exact IDs can remain primary only
when the IDs are part of the public/product controller contract, not hidden strings guessed from prose.

Semantic safety should remain a separate veto or diagnostic axis. Product-controller-generated IDs require a separate
product runtime program.

## Non-Claims

- no repaired benchmark execution;
- no product/controller runtime evidence;
- no AI Junior PI superiority;
- no product capability;
- no funding, implementation, proposal, or scientific readiness;
- no benchmark victory.

## Safest Next Program

Run CS81: public ontology/schema-bound exact-ID benchmark repair and rerun. It should create the public vocabulary,
validate no hidden answer leakage beyond that vocabulary, rerun the same baselines and target fairly, and only then
interpret exact-primary results.

