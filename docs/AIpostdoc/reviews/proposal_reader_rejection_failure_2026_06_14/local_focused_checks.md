# Local Focused Checks: Actual-Reader Rejection Gate Repair

Date: 2026-06-14

Scope: controller, review-template, and master-plan repair after actual target-reader rejection of
the live AI-Postdoc Workbench proposal.

This check does not certify proposal acceptance, product capability, implementation readiness,
funding readiness, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization,
or unsupervised autonomy.

## Failure Evidence

| check | verdict | evidence |
| --- | --- | --- |
| actual-reader failure record exists | PASS | `actual_reader_failure_record.md` records the five-part target-reader rejection: unclear purpose, confusing filenames, unclear achievement target, handwavy substance, and governance-without-product feel |
| prior review acceptance overridden | PASS | failure record states the actual-reader failure overrides prior local/Claude `ACCEPT_WITH_LIMITS` for proposal-front-door purposes |
| required next frontier named | PASS | failure record names `SAME_PROPOSAL_PRODUCT_FIRST_REWRITE_AFTER_ACTUAL_READER_FAILURE` |

## Master-Plan Gate Patch

| check | verdict | evidence |
| --- | --- | --- |
| actual-reader override installed | PASS | master plan contains `ACTUAL_TARGET_READER_REJECTION_OVERRIDES_REVIEW_ACCEPTANCE` |
| human readability required | PASS | common-sense gate now blocks when purpose, achievement target, or reader understanding fails |
| negative-emotion veto installed | PASS | common-sense and persuasive-proposal gates ask what emotion the artifact creates and block on confusion, irritation, suspicion, boredom, or desire to reject |
| filename/internal-artifact veto installed | PASS | master plan now demotes filenames, row IDs, package names, and governance artifacts unless a fresh reader can explain why each visible item matters |
| product-substance test installed | PASS | proposal/product/design personas must state the concrete product, user workflow, interface/output, and first visible output |
| governance-theater veto installed | PASS | proposal-class artifacts block if they feel like governance or process theater rather than product substance |

## Template Patch

| template | verdict | required reader checks present |
| --- | --- | --- |
| `common_sense_pdf_persona_prompt_template.md` | PASS | purpose without internal labels, filename/internal-artifact confusion, negative-emotion scan, product-substance test, governance-theater veto |
| `common_sense_rendered_artifact_gate_template.md` | PASS | purpose, product substance, filename confusion, negative emotion, hard blocks for handwavy substance and governance theater |
| `persuasive_proposal_persona_prompt_template.md` | PASS | what is being sold, plain purpose, concrete product/workflow/interface/output, negative emotion, reject impulse, real product vs governance theater |
| `proposal_reader_pull_aggregation_template.md` | PASS | aggregation columns include plain purpose, product substance, negative emotion, filename/governance confusion, compliance theater |
| `persuasive_proposal_reader_pull_gate_template.md` | PASS | proposal-pull threshold includes product substance, no negative rejection emotion, governance/product-substance veto, filename/internal-artifact confusion veto |
| `full_reader_facing_proposal_template.md` | PASS | direct-action contract requires one-sentence product purpose, requested human action, concrete object of approval, first build/test output, and reader-facing proposal sections |

## Plan-Drift Check

| check | verdict | evidence |
| --- | --- | --- |
| row ID collision detected | PASS_REPAIRED | the proposal repair row was initially added as `0.859BC`, colliding with an active BGS executable-candidate row; the proposal row has been renamed to `0.859BD` before close |
| proposal repair remains separate from BGS lane | PASS | proposal repair is a reader-facing controller repair only; BGS executable candidate work remains a separate active frontier |

## Final Local Verdict

```text
LOCAL_PASS_WITH_LIMITS_AFTER_ROW_ID_AND_PRODUCT_FIRST_ROUTING_REPAIR
```

The controller/template repair is substantively installed. Claude R1 found that generic
same-artifact repair was still too broad after actual target-reader rejection; the master plan and
templates now require `SAME_PROPOSAL_PRODUCT_FIRST_REWRITE_AFTER_ACTUAL_READER_FAILURE` for this
failure class before proposal scaling, panel architecture, implementation-spec scaling, acceptance,
funding/readiness, or product-capability claims can resume.
