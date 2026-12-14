# Actual Reader Failure Record: Proposal Feels Like Governance Without Product Substance

Date: 2026-06-14

Live artifact that failed actual-reader review:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.pdf
```

Antecedent rows:

```text
0.859AZ same-proposal detailed building-plan excerpt integration
0.859AX six-primitives detailed interface and agent-building plan
0.859AU2 same-proposal build-substance integration
```

## Actual Reader Feedback

The target reader reported:

```text
1. I don't understand the purpose.
2. I am not sure what all those filenames are for.
3. I am not sure what we actually try to achieve.
4. It feels very handwavy, without much substance.
5. It feels like a governance thing without any real product substance.
```

This is a hard proposal failure. It overrides the prior local and Claude `ACCEPT_WITH_LIMITS`
records for proposal-front-door purposes.

## Diagnosis

The proposal failed because it made internal control surfaces too visible before the reader had a
plain product object to care about.

The reader was asked to tolerate:

```text
file names
row IDs
close records
due-diligence packets
non-claim ledgers
governance vocabulary
artifact-package references
```

before the product purpose became emotionally and practically obvious.

The result was not trust. It was negative reader emotion:

```text
confusion
irritation
suspicion of handwaving
desire to reject as governance theater
```

## Failed Prior Review Pattern

The prior reviews asked whether the artifact was bounded, concrete, non-overclaiming, and more
human-readable than earlier drafts. Those questions were insufficient.

Future proposal reviews must fail closed if a fresh or actual target reader cannot answer:

```text
What is the product?
What problem does it solve?
What exactly are we trying to achieve?
Why do these details matter?
What should be built or evaluated first?
Why should I not reject this as governance/process theater?
```

They must also ask:

```text
What negative emotion does the proposal create?
Does any part make the reader want to stop, reject, or search for a professional excuse to avoid reading?
```

## Required Controller Lesson

All proposal-class review prompts and gates must explicitly test:

```text
human readability
plain purpose
concrete product object
reader understanding without filenames or repo history
negative emotion / rejection impulse
governance-theater suspicion
filenames and internal artifact names demoted to due diligence unless they serve a visible reader purpose
```

## Failure Labels

```text
actual_reader_rejection_overrides_review_acceptance
proposal_purpose_not_understood_by_target_reader
filenames_confused_as_product_substance
governance_artifacts_substituted_for_product
negative_reader_emotion_unchecked
handwavy_product_substance_after_build_plan
review_acceptance_missed_actual_reader_confusion
bounded_nonclaim_review_substituted_for_human_understanding
```

## Required Next Action

The next proposal-facing frontier must be a same-proposal product-first rewrite, not a builder
specification, more due diligence, or another governance packet:

```text
SAME_PROPOSAL_PRODUCT_FIRST_REWRITE_AFTER_ACTUAL_READER_FAILURE
```

The rewrite should:

```text
start with one plain product sentence
remove most filenames and row IDs from the main body
show two or three concrete workflows in ordinary language
explain the interface a PI sees
explain the behind-the-scenes state only after the user-facing product is clear
answer why this is not just a prompt
move filenames and artifact-pack references to due diligence
```

## Non-Claims

This failure record does not certify proposal acceptance, product capability, implementation
readiness, funding readiness, thesis progress, BGS correctness, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised autonomy.
