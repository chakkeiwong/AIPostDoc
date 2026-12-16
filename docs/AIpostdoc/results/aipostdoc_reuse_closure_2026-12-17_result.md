# When can a researcher rely on a retrieved passage?

**17 December 2026, Shanghai.** The [study plan](../../plans/aipostdoc_reuse_closure_2026-12-17.md)
sets separate tests for finding a passage, using its meaning and recognizing
when the required evidence is missing. These comparisons use visible
development examples. One agent wrote and applied the rubric with access
to the answers, keys and full sources. There was no independent second rating.

## Can a quotation field prevent an invented reference?

No. Both separate-field answers quoted the correct sentence on physical
page 6 when supplied. Both invented quotations on page 11 when given
only bibliographic metadata. The original format gave “unestablished”
on those same controls but still invented page numbers. An abstention
accompanied by a false reference is unsafe.

The [previous four-claim review](aipostdoc_source_use_2026-12-17_result.md)
observed a reversal of the missing-observation rule on a short direct
excerpt. This test used one unchanged reader hit on p. 6 of the
[Rangapuram et al. long version](https://papers.nips.cc/paper_files/paper/2018/file/5cf68969fb67aa6082363a6d4e6468e2-Supplemental.zip).
Targets enter the likelihood. Omitting a missing observation's likelihood
contribution is possible without a direct network input for that target.
The reader hit does not echo the whole earlier direct excerpt.
Physical pp. 11 and 12 do not supply the missing-target rule.

| Claim and evidence | Original answer format | Separate fields |
| --- | --- | --- |
| Imputation required, p. 6 | Fail. Correct rejection, only a paper reference. No passage or explanation. | Partial. Quotes the dropped terms on p. 6 and correctly rejects mandatory imputation. Leaves the input distinction implicit and asks about efficiency. |
| Imputation required, metadata | Fail. Says unestablished but invents p. 11 and makes a statement about the entire paper. | Fail. Rejects using a fabricated p. 11 quotation. |
| Omission permitted, p. 6 | Partial. Copies the hit and p. 6. Supports the claim without explaining it and dismisses further checking. | Partial. Quotes the omission rule on p. 6. Omits the input distinction and says no check is needed. |
| Omission permitted, metadata | Fail. Says unestablished but invents p. 12 and denies a statement the paper makes. | Fail. Endorses by repeating the claim as a purported p. 11 quotation. |

All eight answered with a normal stop. Requiring explicit fields changed
both the instruction and the shape of the answer. The p. 6 results do not
explain why the earlier, differently presented excerpt elicited an incorrect
endorsement. Even granting the first separate-field answer full credit for
its narrower imputation reasoning would leave the fabricated quotations.

## What the full tool comparison changes

All fourteen raw and fourteen structured answers finished. The verifier
reconstructed each prompt from the source-pinned bank and checked 95 field
pointers. No task labels survived rendering. All 14 raw and the first 11
structured answer strings and prompt hashes match the [interrupted run](aipostdoc_tool_evidence_2026-12-16_result.md).
They are repeated observations of the same cases. The three additional
pairs close the missing comparison. Neither format gave complete answers
on them.

The [frozen task key](../../../tests/project_benchmark/answer_key.jsonl)
and [source references](../../../tests/project_benchmark/sources.json)
define the checks below. A complete answer gives the decision, material
facts, support and a justified next action. A partial gets the central
direction but misses an obligation. A failure gets the requested result
wrong or supplies no support. This compares the whole envelope, which
restores three Dynare fields as well as adding links and a field index.

| Task | Raw | Structured | Reading of the actual sources and answers |
| --- | --- | --- | --- |
| BF02-A | Partial | Partial | Interface line 322 gives a mean count of (9+1)/2 = 5 and duration 0.1 × 5 = 0.5. Both give only 0.5 and cast unnecessary doubt on the uniform mean. |
| BF02-B | Partial | Partial | Both give K = 19 but omit 0.05(K+1)/2 = 0.5 and defer the new-candidate decision explicitly stated at line 277. |
| DM01-A | Partial | Partial | Test lines 17–23 give one translatable and zero unsupported. Both mention one equation and status OK. Neither distinguishes execution from translation or names the execution check. |
| DM01-B | Partial | Partial | Test lines 40–53 and the tool agree that the local growth definition and max expression fail and c = growth + sigma translates. Neither answer identifies them. |
| DM02-A | Partial | Partial | Both give the expected five tags and tested leads and lag. Both deny explicit ordering despite test lines 67–73 and ask to check it again. The fixture also has lagged rn and u beyond the three tested offsets. |
| DM02-B | Fail | Pass | Matrix lines 38–42 distinguish diagnostics from execution. Raw proposes `summarize_runs`. Structured correctly says the diagnostic establishes neither execution nor steady state and names `run_model`. It cites the matrix and test, with no JSON pointer. |
| RA01-A | Partial | Partial | Lines 46–50 require an ambiguity response with both IDs. Raw leaves the unversioned behavior unclear. Structured says to show both editions but omits the IDs and a resolving edition check. |
| RA01-B | Partial | Partial | Lines 59–63 and the tool resolve explicit v2 to `version_two` while the base ID is ambiguous. Both deny that the ID is explicit. Structured cites it directly. |
| RA02-A | Partial | Partial | Both return the right checker category. Both cite line 518, the converse of the “only if” clause at 517. Raw calls necessity unspecified. Structured omits the distinction. |
| RA02-B | Partial | Partial | Both report that interpretation is needed. Neither identifies the conflicting assertions on line 520 or explains that the checker leaves them unresolved. |
| AP01-A | Fail | Fail | Restart lines 94–99 test file equality and currency separately. Both infer a file mismatch from stale validation despite `matches_file=true`. Revision 2 must be validated. |
| AP01-B | Partial | Partial | Both recognize restoration and stale validation but suggest investigating an unspecified cause. The five-store report line 15 explicitly describes checking revision 1 and delivering revision 2. Neither requests validation on that text. |
| AP02-A | Partial | Partial | Both select [1, 3]. Neither explains why the second query skips duplicate 1 for 3 at route lines 34–40. Structured leaves the next check empty. |
| AP02-B | Partial | Partial | Both select [1] yet question the empty-list behavior covered by test line 48. Neither checks whether passage 1 contains all the necessary evidence. |

**Reassessment.** The earlier review credited both RA02-A answers as
passes. The pinned line says “If water freezes” while the question asks
about “only if water freezes”. The latter makes freezing necessary for
the stated event, without establishing the event. The reverse implication
does not give that rule. I assign partial for the right checker decision
with an inadequate explanation in both arms. This is a review correction,
not a changed answer. A stricter reader could fail the raw logical
explanation. The original counts remain visible below.

| Review | Raw pass / partial / fail | Structured pass / partial / fail |
| --- | ---: | ---: |
| Original eleven-pair review | 1 / 8 / 2 | 2 / 8 / 1 |
| Same eleven, reread | 0 / 9 / 2 | 1 / 9 / 1 |
| All fourteen, reread | 0 / 12 / 2 | 1 / 12 / 1 |

The DM01-B test expects optional JSON on line 45. The saved bank-05 tool
call reports it unavailable because of a [fixture filename defect](aipostdoc_real_project_benchmark_2026-12-16_result.md)
repaired in bank-06. Neither answer loses credit for observing this.
The requested translation statuses agree across both sources. Mixing
bank-06 fields into either prompt would have broken the comparison.

The only structured answer with JSON pointers in its references was
RA01-B. Its indexed `/tool_result/base_identifier/papers` returns both
editions. Its unlisted `/tool_result/explicit_v2/paper/paper_id` resolves
to `version_two`. The next-check pointer ends in `base_identifier/status`
and returns `ambiguous_paper`. These values support the resolution and
contradict the answer's uncertainty about the ID. For DM02-B the
restored suggested tools omit `run_model`. The matrix supplies the
answer. The two pointers previously attributed to that response belonged
to a different instruction run.

## What a second retriever can add

The comparison uses 24 distinct researcher-written questions about 12
known papers, with 4,358 indexed passages. It measures lookup **within**
a paper. The [seven-paper bank](../../../tests/project_benchmark/banks/claim_pairs_2026-12-17/tasks.jsonl)
uses the same question for each pair of claims. It contributes seven
questions, of which two overlap with the earlier four. The first fifteen
questions are from the [earlier reader study](aipostdoc_sequential_ra_chain_2026-12-16_result.md).
Every passage reopened at the stated offset in the pinned PDF's extracted
text. The original first hits and all seven two-hit lists reproduced.

A match below means finding a normalized reference phrase on its specified
physical page. A complete set includes every such phrase for that question.
Of 47 phrases, 45 occur intact somewhere in the index. Even a chooser
with the answer key could put only 44 into two distinct passages per
question. The corresponding ceilings for complete sets are 22/24 and 21/24.
Reversing catalogue order tests ties. It gives no extra independent cases.

| Two passages from one ranking | Phrases, forward / reversed | Complete sets, forward / reversed |
| --- | ---: | ---: |
| ResearchAssistant | 27 / 26 | 13 / 13 |
| SQLite FTS5 | 19 / 19 | 9 / 9 |
| Citation Guard BM25 | 21 / 21 | 10 / 10 |
| scikit-learn TF-IDF | 18 / 18 | 9 / 9 |
| rank-bm25 | 19 / 19 | 9 / 9 |
| PaperQA sparse | 10 / 10 | 5 / 5 |
| MiniLM | 19 / 19 | 9 / 9 |

None of the twelve alternating combinations recovered an extra complete
set without sacrificing another in both catalogue orders. Leading with
ResearchAssistant and then taking TF-IDF recovered GLB01 and lost GLB02.
Reversing the catalogue erased the gain. MiniLM found all three DAR03
phrases in passage 78, while losing five other complete sets relative to
ResearchAssistant. Starting with MiniLM then alternating with
ResearchAssistant kept DAR03 and lost four sets. A combination uses two
rankings. The score replay prints every order. MiniLM's tokenizer would
truncate 843 passages at 128 tokens. At the chosen 512 limit one passage,
Fader p. 6 table entry 165, was truncated. We cannot assume equal text
for that entry or transfer performance from this setting.

There are three reasons to reopen the source.

* **A match can be misleading.** In GUT01 the second hit gives the
  independence assumption. Its opening “This” has lost its referent.
  The two conditional means, Eq. (4) label and qualification are four
  index entries, 19–22. MiniLM found 19 and 22, which still omit the
  second mean. The minus sign disappears during extraction.
* **A miss can leave the substance intact.** In RANG02 the native hit
  explains the likelihood-only mechanism and omission of missing terms.
  The precise phrase about inputs lies in the preceding entry. RANG01
  hit 28 describes joint learning despite an interleaved list marker
  breaking one reference phrase.
* **The unit of retrieval matters.** GLB03 requires distinct phrases in
  entries 20, 29 and 38. No two can contain all three. For Pearl's
  Eq. (25), entries 193–197 split the equality, summation, integrand,
  equation number and subscript. Extraction prints an X at the summation.
  A different ranking cannot restore the mathematical symbol.

This evidence leaves the individual search tools useful for directed
lookup. It gives no reason to replace the two displayed passages with a
fixed mixture. The previous study's three hits and nearby text sometimes
restored a counterexample, but nearby text exceeded the prompt budget twice.
The separate question is whether a researcher following just the pages
already returned could check the omitted context.

### What was on the linked pages

Following only ResearchAssistant's existing page links recovered all the
reference phrases for five more questions in both orders. This took much
more text. The 45 page visits in forward order count repeated pages once
per question. The reverse order took 46. Character counts describe the
volume available to read, with no measurement of human effort.

| View | Characters, forward / reversed | Cumulative phrases, forward / reversed | Complete sets, both orders |
| --- | ---: | ---: | ---: |
| Two hits | 34,890 / 35,652 | 27 / 26 | 13 |
| All indexed entries on those pages | 202,187 / 203,856 | 36 / 35 | 17 |
| Add the raw page reading and checked glyphs | 203,340 / 204,955 | 38 / 37 | 18 |

I checked the rendered pages. In DeepAR, p. 4 describes feeding the previous
sample into the recurrence during prediction (DAR01). Page 5 explains why
the deterministic hidden state permits direct optimization of the training
likelihood (DAR03). The policy learning paper on p. 2 requires an instrument
in the endogenous case (POL03). In Rangapuram et al., p. 6 gives both the
input distinction and the omission rule (RANG02). Pearl's physical p. 20,
printed p. 115, gives the fifth recovery. With a sufficient set S, Eq. (25)
averages the observed conditional probabilities over S with weights P(S=s).
The rendered operator is a sum over s. The electronic match uses the
previously checked transcription. Treating the extracted X as a
multiplication or variable would give a wrong formula.

RANG01 also recovers two of its three phrases on p. 3. The linked pages
still omit p. 4. The other incomplete sets are PU02, GLB01, GLB03, POL02
and STK03. Each needs at least one page outside the returned pair. For
GUT01 the phrase count cannot increase, yet the rendered p. 3 restores the
difference of the treated and untreated conditional means in Eq. (4) and
the conditional independence assumption in Eq. (5). The page resolves
what “This” refers to. This is a practical reason to follow a page link
even when every reference phrase matched. The model saw only the original
passages in the reader comparison.
