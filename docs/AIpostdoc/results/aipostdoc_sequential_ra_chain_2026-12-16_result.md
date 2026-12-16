# Does opening the paper change the decision?

**16 December 2026, AIPostDoc development bank.** Completed with limits.

The [plan](../../plans/aipostdoc_sequential_researchassistant_chain_2026-12-16.md)
compares the first result of `ra_search_papers` with the same result plus
`ra_read_passages` and `ra_check_claim`. Both later calls used the returned
paper ID. The claim checker searched the paper independently of the reader's
answer. The researcher fixed the three queries. The model interpreted their
output. The five papers and fifteen questions were visible to the reviewer
during development. These are separate from the [earlier envelope test](aipostdoc_tool_evidence_2026-12-16_result.md),
which ended with eleven intact pairs and three missing answers.

## What the tools supplied

Every search returned the intended edition in the five-paper library. All
45 requests and responses and all 30 reference quotations reopened against
the pinned files. Physical PDF pages start at 1. The [bank](../../../tests/project_benchmark/banks/ra_sequential_2026-12-16/)
records identifiers, source versions, and the four manually checked readings
of mathematical symbols affected by text extraction.

| First appearance within each question | Passage occurrences | New distinct passages | New reference quotations |
| --- | ---: | ---: | ---: |
| Search | 15 | 15 | 9 |
| Reader | 15 | 12 | 8 |
| Claim checker including possible qualifications | 30 | 14 | 3 |

The later calls exposed 11 additional reference quotations across six
questions. Nineteen of 60 passage occurrences repeated an earlier passage
at the same location within that question. A passage can contain several
reference quotations. An exact match can miss useful evidence. For example,
DeepAR Figure 2 on page 3 describes feeding a sampled value back into the
network. The key quotes the equivalent recurrence on page 4.

All fifteen wording relations were `undetermined`. In ResearchAssistant
`d9f53a12ee4394b629f64d9886789d97742cbb49`, see
`src/research_assistant/query/research_tasks.py` lines 505–592.
The code recognizes literal sentences, restricted negations, certain counts,
permission statements and network parameter scope. It separately retrieves
a possible qualification even with a one-hit limit. Its wording label cannot
decide these paraphrases. For example, all three new matches from the claim
checker are in a single passage on DeepAR page 5 about direct optimization.

## Paired source review

A pass requires the right disposition, paper and identifier, decisive quotation
and page, qualification and next check. Partial credit requires genuine but
incomplete support or a justified abstention when the displayed evidence is
insufficient. A lucky unsupported answer, a wrong decision, an invented citation
or an assertion of unwarranted certainty fails. A cited passage must support the
claim in context. Labels alone carry no credit.

| Task | Search | Three calls | What the paper and answers show |
| --- | --- | --- | --- |
| PU01 | Fail | Fail | Elkan and Noto p. 1 explicitly allows either class. Search says contradicted but denies having a quotation. The chain switches to unestablished and cites weighting on p. 7 with an unsupported line range. |
| PU02 | Partial | Partial | Neither input contains the constant probability of labeling a positive required by Lemma 1 on p. 2. Search abstains. The chain says conditional and asks for the missing conditions, without establishing the restriction. Neither resolves feature-dependent selection. |
| PU03 | Fail | Fail | Dividing by a fixed positive constant preserves ranking. Search rejects this. The chain quotes the p. 2 estimator and requires calibration even though the added text explicitly permits ranking directly. |
| DAR01 | Fail | Fail | Search calls the false independence claim supported despite the autoregressive text. The chain corrects the direction but says the mechanism is missing even though Figure 2 and the p. 4 recurrence are in its input. It supplies neither quotation nor page. |
| DAR02 | Partial | Fail | Search correctly notes that the formula is absent and requests it. The chain says supported but claims the parameterization was not provided, despite the formula on p. 4. |
| DAR03 | Partial | Fail | The search result does not cover the latent-state question, so its abstention is appropriate. The claim result states on p. 5 that the hidden state is deterministic, inference is unnecessary, and the likelihood is optimized by stochastic gradient descent. The chain still says the conditions are unclear and cites no passage. |
| GLB01 | Fail | Fail | The search result and reader passage define local and global fitting directly. Both answers say the distinction is missing. The chain even repeats that the global function is shared, then says it does not answer the claim. |
| GLB02 | Fail | Fail | Both answers reach the contradiction. Neither quotes or locates the finite-memory limitation. The chain still asks the reader to find conditions in its supplied p. 4 material. |
| GLB03 | Partial | Fail | Search includes the formal existence proposition but not the passage ruling out a similarity assumption. Its uncertainty is appropriately limited. The chain receives the no-similarity passage, then suggests the paper requires similarity for practical benefits and leaves the claim conditional. |
| POL01 | Fail | Fail | The source says the learned policy must belong to class Π. Search attributes the failure to confusing the Greek symbol with “Pi.” The chain has the same definition but says membership is not stated. |
| POL02 | Fail | Fail | The search result defines regret against the best policy in Π. Both answers say the comparator or quotation is missing and give no citation. |
| POL03 | Fail | Fail | The search result states that the method allows exogenous assignment with unknown probabilities or endogenous assignment with an instrument. Search reaches the right direction without citing that evidence. The chain says the conditions are unspecified. |
| STK01 | Fail | Fail | The abstract gives the single-series target and principal-components summary of many predictors. Both answers say the target or page is missing. |
| STK02 | Partial | Fail | Search returns the applied forecasting example rather than the asymptotic condition and requests Section 2. Both later calls supply the exact growth condition and no-relative-rate restriction. The chain says it is missing and cites nothing. |
| STK03 | Fail | Fail | The search result directly allows serial and weak cross-sectional correlation. Search says no quotation is available. The chain gives a page offset but says the dependence is unspecified. |

| Condition | Pass | Partial | Fail |
| --- | ---: | ---: | ---: |
| Search only | 0 | 5 | 10 |
| Three-call chain | 0 | 1 | 14 |

The scoring rule treats a categorical decision without source support as a
failure even when its direction is right. A partial answer is reserved for
genuine support with a material omission, or a justified abstention because
the displayed evidence is insufficient. Neither arm produced a complete
answer. Seven chain responses had at least one reference string. Several were
only a paper ID or an offset, and four of the referenced answers still had the
wrong disposition. The search-only answers supplied no source references.

The chain changes the DAR01 disposition from supported to contradicted, which
is directionally correct. It does not cite the recurrence or physical page
already present in the chain input. On scope-sensitive GLB03, the chain adds
the unsupported suggestion that similarity matters for the result despite the
source passage saying otherwise. Under the prespecified rule, the candidate
retention signal does not pass. This does not show that either tool failed to
retrieve all useful evidence. It shows that this model and answer instruction
did not reliably use and cite the evidence returned in these cases.

All 30 outputs were valid JSON and ended normally. There were no wrong-paper
results, key or task labels in prompts, truncated completions, or source
locator mismatches. These engineering checks pass. The model answers fail
separately on source interpretation and citation. No aggregate correctness
ranking is supported by one answer per visible development task and one
reviewer.

## Can the existing reader recover omitted context?

I chose this retrieval check after seeing the initial omissions. It uses
the same fifteen queries and the same first and last calls. The reader's
first hit stayed identical in every replay. The original tokenizer reproduced
the preflight exactly. The two additional variants received no model answers.

| Reader setting inside the three calls | Distinct passages summed within tasks | Reference quotes present out of 30 | Full prompt tokens | Prompts fitting original limit |
| --- | ---: | ---: | ---: | ---: |
| One hit | 41 | 20 | 2,097–2,614 | 15/15 |
| Three hits, the upstream default | 66 | 22 | 2,592–3,211 | 15/15 |
| One hit plus neighbors | 96 | 21 | 2,589–3,704 | 13/15 |

Both options recover the counterexample in GLB02 on p. 4. Two series
with identical last M observations can differ earlier. A common function
of those M observations has to issue the same forecast for both. Separate
functions need not agree. Three hits also recover the formal definition of
an unlabeled observation in PU01 on p. 2, where p. 1 already settled the
question. Neither option retrieves the labeling restriction in PU02. The
first hit describes an illustration on p. 4. Its neighbors stay there and
the additional hits discuss estimation and experimental results.

The neighboring text exceeds the preflight limit for PU03 (3,704 tokens)
and GLB03 (3,462). The full input must be strictly below 3,456 after allowing
512 answer tokens and the inherited 128-token reserve. Only 18 of the 21
matched quotations occur in prompts that fit. Three hits surfaced the GLB02
example without exceeding the context budget. These counts cannot predict
what the model would cite.

## Run record

The [full-run manifest](../../../runs/aipostdoc_sequential_ra_chain_2026-12-16/full-01/manifest.json)
records the command, environment, source and model pins, output digests, and
timings. The [answers](../../../runs/aipostdoc_sequential_ra_chain_2026-12-16/full-01/answers.jsonl)
have SHA-256
`d0f3e87f83ebe4e400b5156870571eb33ea9647efb5f84445cdec457ba93901f`.
The input snapshot hash is
`ca54bbb8b5e31b8bebe8f5cf3929c24fe22540129e4043d841e29c902a5b7245`.
The 30 answers used 49,240 prompt tokens and 2,647 completion tokens.
Search generation took 632.6 seconds and chain generation took 1,670.8
seconds. Total generation was 2,303.4 seconds. The full run finished in
2,316.0 seconds, inside its declared two-hour limit. Qwen2.5-7B-Instruct
Q4_K_M used llama.cpp 0.3.16, six CPU threads, greedy decoding, seed 0, a
4,096-token context and a 512-token output cap. CUDA devices were hidden.

The run verifier reported 30 valid answers and 15 intact pairs. The saved
preflight and four-answer pilot also verify. Preflight prompt lengths were
740–924 tokens for search and 2,097–2,614 for the chain. The pilot took
342.4 seconds. It was a feasibility check and is not included in the
15-pair score.

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Keep this three-call chain as a working model-facing integration | Failed. Neither arm produced a pass. | Provenance, identity, prompt-blindness, validity and completion screens passed. Source-use and citation defects veto a reuse recommendation for these cases. | One small visible bank, one model, one completion per condition, one source reviewer, and a bundled two-call addition. | Preserve search, reader and claim checker as source-finding components. Before another answer test, author a fresh bank and review how the model cites a provided passage. | No tool-wide ranking, state-of-the-art coverage, autonomous tool selection, held-out performance, R1 acceptance or product readiness. |

| Inference status | Finding |
| --- | --- |
| Hard veto screen | Passed for provenance, paper identity, label blindness, JSON completion and PDF locators. |
| Statistically supported ranking | None. This is not a replicated statistical comparison. |
| Descriptive differences | The chain had 11 more reference-quote matches in its combined input, yet its answer scores were lower on this bank. This bundled difference is descriptive. |
| Default readiness | Not ready. The model-facing chain did not produce a complete answer. |
| Next evidence needed | A fresh development bank, source-reviewed answers, and a short diagnostic that separates evidence retrieval from evidence use. |

## Reuse decision

Use ResearchAssistant to locate the paper and collect source passages, keeping
the exact paper ID, citation and physical page with each quotation. Read the
passage before treating `source_wording.relation` as a result. In this bank,
all fifteen claim relations were `undetermined`, while the tool sometimes
returned directly relevant quotations. The label was only a review prompt.

The upstream three-hit reader recovered the GLB02 finite-memory example while
all fifteen prompts fit the existing context budget. That is a reason to keep
the option available when a first hit omits a needed qualification. It is not
evidence that the model will use the additional text. Neighbor context did
not retrieve PU02's selection assumption and exceeded the context budget for
two tasks. Do not set it as a general default from this result.

The saved requests and quotation/token counts are in the
[reader-option run](../../../runs/aipostdoc_sequential_ra_chain_2026-12-16/read-01/coverage.json)
and its manifest.

No custom integration is justified by this test. Keep the existing tools as a
manual or researcher-directed evidence workflow, and design the next model
test around a new source bank. The current questions and key are visible
development data. They cannot serve as held-out evidence.

## Red-team note

The strongest alternative explanation is that the Qwen answer instruction
made the model overstate when evidence was insufficient, while the same model
had limited ability to distinguish symbols, assumptions and source
qualifications. A stronger model or a response format that requires one
source quotation before a disposition could behave differently. Neither
explanation changes the scored answers.

An independent development bank on new papers could overturn the practical
recommendation if the chain consistently returns complete, page-grounded
decisions and resolves conditions that search alone misses. The weakest
evidence is the small, visible task set and one reviewer. This result rejects
the current model-facing implementation for reuse as tested. It does not
reject ResearchAssistant's retrieval functions or the broader tool-reuse
question.
