# V2 Phase 1: Defect To User Pain

Review target: `defect_to_user_pain_closed_loop_review`

## Objective

Convert the major case-study defects into human/product pains before architecture or prose begins.

## Contract

Each row must contain:

```text
case_defect_id
case defect
researcher/user pain
evidence signal
why the pain matters for an AI-PostDoc product
veto diagnostic
repair action if veto fires
```

## Closed-Loop Step

For each defect, execute one row, diagnose it, repair the same row if needed, then integrate.

Veto diagnostics:

- defect is only an artifact label;
- pain describes agent embarrassment rather than researcher friction;
- pain has no consequence for future product behavior;
- pain is too broad to drive a surface or workflow.

Advancement condition: every retained defect row names a researcher pain concrete enough to drive
a product capability in Phase 2.

Non-claims: this phase does not choose the architecture, certify thesis progress, or imply BGS
scientific correctness.
