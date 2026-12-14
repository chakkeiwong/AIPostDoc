# Appendix Reader-Utility Disposition

Date: 2026-05-25

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

Baseline failure:

```text
appendix_reader_utility_failed
```

The current generated appendix is not allowed to remain as audit residue or page filler. Appendix
material may remain only if it lets a reader reproduce a decision, inspect evidence, trace a
product consequence, or build/test a component.

## Appendix Reader-Utility Gate

| appendix_unit_id | unit description | reproduce a decision | inspect evidence | trace product consequence | build/test component | decision | evidence location |
| --- | --- | --- | --- | --- | --- | --- | --- |
| APP-01 | Current "Packet Fulfillment Seeds" table | fail | partial | partial | fail | summarize | Existing generated appendix; rewrite as compact product-gate trace only |
| APP-02 | Current "Artifact Integration Seeds" table | fail | partial | fail | fail | demote | Existing generated appendix; source ledger belongs in archive, not thesis appendix |
| APP-03 | Current "Worked Scenario Seeds" table | fail | fail | partial | fail | cut | Existing generated appendix; unreadable and repeats old scenario scaffold pressure |
| APP-04 | Product proposal substrate summary | pass | pass | pass | pass | keep | New appendix should point to BPP rows and thesis body sections |
| APP-05 | Appendix disposition summary | pass | pass | pass | partial | keep | Shows why old appendix material was cut/demoted/summarized |
| APP-06 | MVP evaluation fixtures | pass | pass | pass | pass | keep | Helps distinguish AI Postdoc from rule-governed doc generator |

## Anti-Filler Checks

| check_id | check | artifact status | required action if failed | pass_fail |
| --- | --- | --- | --- | --- |
| APP-NC01 | appendix unit exists mainly to increase pages | Current long seed tables create page-mass pressure. | cut or demote | PASS: old tables not retained as page mass |
| APP-NC02 | appendix unit repeats ledger rows without product consequence | Artifact Integration Seeds repeat artifact IDs without enough product consequence. | demote or summarize | PASS: demote |
| APP-NC03 | appendix unit is unreadable to the intended thesis reader | Worked Scenario Seeds are not a useful reader surface. | cut | PASS: cut |
| APP-NC04 | appendix unit is cited as progress without body integration | Prior appendix risked audit-credit substitution. | remove progress claim | PASS: appendix gets zero progress credit |
| APP-NC05 | appendix unit cannot answer what the reader should do with it | Old scenario/ledger tables do not tell the reader what to build. | cut or demote | PASS: cut/demote |

## Required Disposition For Rewrite

| current appendix material | disposition | rewrite consequence |
| --- | --- | --- |
| Packet Fulfillment Seeds | summarize | Keep only a compact table mapping product gate rows to body sections. |
| Artifact Integration Seeds | demote | Move source-ledger detail out of thesis-credit appendix; case evidence appears selectively in body. |
| Worked Scenario Seeds | cut | Remove old label and scenario-seed table entirely. |
| New product proposal gate summary | keep | Appendix can list BPP row locations after body rewrite. |
| New anti-generator evaluation fixtures | keep | Appendix can preserve test cases for distinguishing AI Postdoc from doc generator. |

## Reader Utility Standard For Final Appendix

The final appendix should be short and navigable. It may include:

- a product proposal gate trace showing where BPP-01 through BPP-13 appear in the body;
- the appendix disposition summary;
- compact anti-generator evaluation fixtures;
- review authority records if they help reproduce a decision.

It must not include:

- copied corpus ledger rows for page mass;
- scenario seeds that revive the old scaffold;
- audit residue that does not help build, test, inspect, or reproduce a decision;
- claims that appendix presence is thesis progress.

## Non-Claims

This appendix disposition does not claim:

- Phase 7 acceptance;
- thesis progress certification;
- monograph completion;
- BGS correctness;
- corrected-model status;
- implementation readiness;
- production readiness.
