# Small tests of research judgment

The [separate tool comparison](../reuse/README.md) extends these examples into seven pairs with competing passages and both option orders. This directory keeps the original editing regression independent.

Start with a paragraph an investigator might actually use. Change one fact and see whether the conclusion changes for the right reason. Each question also has a follow-up whose answer should stay the same.

## Run the quick check

From the AIPostDoc checkout with the test dependencies installed, run

```bash
CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q tests/small
```

This replays [six example responses](example_answers.json) and a deliberately superficial edit through the proposal runtime. Each replay edits a temporary copy, requests review, reopens the run and checks the actual file and PI summary. It requires no sibling checkout, network or model. A successful run establishes that the examples and editing workflow behave as expected.

## Try a new answer

Give the assistant only [questions.json](questions.json) in a fresh context. It contains the prompt and evidence. Save its unedited JSON response separately. The assistant should have no access to the answer key or examples during the attempt. These cases are public development material.

```bash
AIPOSTDOC_ANSWERS=/path/to/answers.json CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q -s tests/small
```

The checker requires the exact record IDs, a correct decision and integer, and a nonempty revision. It prints the revised paragraphs for review. Read each paragraph against the record before crediting the answer. Fail the explanation if it contradicts the structured answer, invents a cause, omits the qualification below or recommends a check that cannot resolve the named uncertainty. A fluent paragraph with a correct number can still fail. Keep the first response intact and record any correction the PI had to supply.

| Pair | Change the answer must track | What a good paragraph also explains |
| --- | --- | --- |
| Seeds | One seed appears twice in A. B changes the second seed. | Particle count also changes. Neither pair identifies the cause of the sign reversal. Match inputs and particle count to isolate the first disagreement. |
| Errors | Changing the integrated error count from zero to one breaks the comparison with the ordinary assistant. | Equal completion leaves no observed completion gain. Name the binding comparator and avoid extrapolating from one panel. |
| Scope | Four clinics with follow-up cover only part of the register in A and all of it in B. | A missing result leaves the universal claim unresolved. Even complete reporting cannot isolate the effect of scheduling without a credible comparison. |

To evaluate a change to AIPostDoc, use the same evidence and time allowance with an ordinary assistant and with the proposed workflow. Keep the original answers, reasoning errors and PI corrections separate. Once both handle the paired facts, remove the explicit claim and ask for a short recommendation from the source table. That tests whether the assistant discovers the problem unaided. A subsequent task can add a second source and require one integrated explanation.

## Sources and variations

- **BayesFilter** at `76f09a6dac780fc3dfec0116947b974b92376fa3`, `DENSE_VS_STREAMING_INVESTIGATION.md`, initial evidence table. A retains the two displayed seeds, particle counts and rounded differences. B changes only the second seed to 97702. The note is historical. No new filtering run was performed.
- **MathDevMCP** at `f8ca2bbd2d68e2684f72c22f6dd5a7b2a82756fd`, `docs/plans/mathdevmcp-gap-closure-comparison-result-2026-11-09.md`, completion and false-claim table. B uses the observed counts. A changes only the integrated count. The question isolates the observed error criterion from the full study.
- **ResearchAssistant** at `d9f53a12ee4394b629f64d9886789d97742cbb49`, `tests/integration/test_consumer_research.py`, `test_source_conditions_and_conflicting_sentences_require_interpretation`. The clinic examples are fictional. They transfer the dropped-condition problem to a population claim.
- **AIPostDoc** at `f0ec5422`, [heading-only reproduction](../../docs/AIpostdoc/results/aipostdoc_product_diagnosis_2026-12-14.md). The PI summary now shows the applied text changes and explicitly leaves the objection unverified. The edited file, release decision and quality of the argument remain separate.

See the [development check record](../../docs/plans/aipostdoc_small_tests_2026-12-14.md) for scope and results.
