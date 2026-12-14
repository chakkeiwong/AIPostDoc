# Claude Review Prompt: Table Readability Recalibration

You are a read-only reviewer. Do not edit files.

Review target:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.txt
```

Recalibration context:

The previous version of this proposal used many dense tables. The target reader is a professor with
30 years of experience and a senior industrial background, and reported that the tables were very
hard to understand and that their purpose was unclear. This invalidated the previous common-sense
table pass.

The repaired version should be judged by a stricter standard:

- can a senior academic/industrial reader understand why each section exists without repo training?
- does the proposal explain the purpose before presenting evidence?
- are former tables converted into human-purpose prose or short lists?
- does the reader understand what decision each layer supports?
- are product/BGS/funding/readiness non-claims preserved after simplification?

Use three personas:

```text
senior professor / PI
senior industrial product practitioner
skeptical external proposal reader
```

For each persona answer:

1. What does the proposal say it is?
2. Can you tell why the former table-like sections are present?
3. Which section is still hardest to understand?
4. Does any section still feel like audit residue rather than proposal prose?
5. What one repair would most improve senior-reader comprehension?

Then give one top-level verdict using exactly one of:

```text
PASS_TABLE_READABILITY_REPAIR_FOR_MEETING_USE
ACCEPT_WITH_REPAIRS_TABLE_READABILITY_REPAIR
BLOCK_TABLE_READABILITY_REPAIR_REQUIRED
```

Block if the proposal still relies on dense tables for the main argument, if section purpose remains
unclear, if the reader cannot identify the decision being asked, or if simplification creates product,
BGS, funding, implementation, or thesis overclaims.
