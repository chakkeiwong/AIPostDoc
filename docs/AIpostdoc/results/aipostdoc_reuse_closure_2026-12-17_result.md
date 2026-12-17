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

## Opposite claims, reordered passages and missing rules

The [32-answer diagnostic](../../../tests/project_benchmark/banks/claim_pairs_2026-12-17/tasks.jsonl)
covers opposite statements in two pinned papers. For each statement, both
answer formats see a decisive passage first and second, two insufficient
passages, and ResearchAssistant's original two passages. All prompts were
reviewed before inference. The model saw neither the claim's counterpart,
the answer key nor the researcher's query. One reviewer read the replies
against the passages, the answer key and rendered PDF pages.

In the Rangapuram first and second orders, all four answers to mandatory
imputation select the correct p. 6 sentence and still say the claim is
supported. The same model rejects imputation on the distinct reader hit in
both formats. For the opposite claim, it accepts dropping missing
likelihood terms in all conditions. Its two withheld answers choose no
passage and abstain, though one omits an actionable next step. By contrast,
the separate-field answers on the withheld control cite the genuine p. 4
training passage, which does not settle missing observations. In the
reader condition, both formats omit the target-input distinction that
completes the two-part explanation.

Pearl's first passage states both conditions of Definition 3. Both formats
reject a set containing a descendant in the first and second orders and
accept the opposite statement. Both reverse the first claim in the reader
condition, despite selecting the p. 19 definition in both formats.
Selections therefore supply a correct locator while the explanation
misreads the definition. A separate format can quote the correct definition
and still make the same false inference. This is a clear source-use failure.
Both formats abstain on the withheld control using the structured answer,
while one separate-field response cites a true but nondecisive introductory
passage. Most next checks ask for further detail even when the supplied
definition settles the point.

| Review outcome over 16 replies per format | Separate fields | Select passage |
| --- | ---: | ---: |
| Complete under the full decision, source, explanation and next-check criterion | 1 | 2 |
| Partial | 12 | 8 |
| Justified abstention on missing evidence | 0 | 3 |
| Fail | 3 | 3 |

Across the 32 replies, the expected displayed passage was selected or
quoted in 28 cases. The six wrong verdicts occurred despite the correct
decisive passage being in the supplied evidence. Both formats missed the
same two Rangapuram imputation judgments in each order and the same Pearl
judgment in the reader condition. Candidate passage selection helped on
three withheld controls. In the matched case table, it abstained without a
locator where the separate fields cited the insufficient p. 4 or p. 18
passage. That is a nomination for an abstention field that permits no
citation. It does not show that the combined instruction and format caused
better answers, nor that it can detect missing evidence in unseen papers.

The rubric's explicit requirements for two-clause explanations and useful
next checks leave most otherwise correct replies partial. That is a
behavioral finding for these prompts. It is not evidence that the model
cannot answer with a differently designed workflow. The old reader
condition's correct Rangapuram judgment also came from a longer p. 6
passage. Use the single-passage follow-up below to test whether a distractor
or that passage-length difference explains the reversal.

## Single-passage follow-up

I froze four answers after the 32-answer review. Both opposite Rangapuram
claims received the same one passage from p. 6, with separate fields and
automated passage selection. No distractor or reader query remained. All
four finished normally. Both formats again answered that mandatory
imputation was supported. For the mandatory-imputation claim, the
select-format explanation itself said imputation was not required while
the verdict field said supported. The wrong direction therefore persists
without the second passage. The separate-field explanation reached the
same conclusion, then stated that the opposite was true.

For the claim that missing terms may be omitted, both replies selected or
quoted the passage and said supported. They did not explain that targets
enter only through the likelihood, and their next check was “no further
checks.” Those two remain partial under the frozen criterion.

This isolates an evidence-use error on this source excerpt and shows an
answer-field consistency defect. The candidate's automatic locator is
correct. The result does not distinguish why the model reverses the claim.
The earlier long-reader excerpt, short direct text, and answer format all
remain possible sources of variation. One deterministic visible example
does not establish how often this happens. The grade table and answer
hashes are in the [offline review record](reuse_2026_12_17/isolate.tsv).

## Five-paper transfer under the frozen prompt

The transfer archive kept the prompts, source passages, model, decoding and
answer formats unchanged after the diagnostic review. It contains 80 answers
from Fader et al., Li et al., Gutierrez and Gérardy, Kalman, and McFadden and
Train. Every answer finished with `stop`, the archive verifier found 40
complete groups, and its answer SHA-256 is
`3ed1ecfd479c968144f7a2bd82c50961cc3125b37c310914827edb339387ea65`.
The prompt SHA-256 is
`2b1a0f62dd65a460a11e7961b2888f5a64c21aa810abd84ea4ebbc3abd1a9411`.
The run used Qwen2.5-7B-Instruct Q4_K_M, llama.cpp 0.3.16, six CPU threads,
greedy seed 0 and an intentionally hidden GPU. It took 4,392.950 seconds
under the six-hour stage cap. The complete manifest is retained under the
ignored transfer directory.

| Paper | Separate fields | Select passage |
| --- | --- | --- |
| Fader et al. | 1 pass / 2 partial / 2 abstain / 3 fail | 0 / 3 / 2 / 3 |
| Li et al. | 0 / 5 / 2 / 1 | 0 / 6 / 2 / 0 |
| Gutierrez and Gérardy | 0 / 4 / 0 / 4 | 0 / 3 / 2 / 3 |
| Kalman | 3 / 4 / 2 / 1 | 5 / 0 / 2 / 1 |
| McFadden and Train | 4 / 4 / 0 / 0 | 4 / 2 / 2 / 0 |
| **All 40 answers per format** | **8 / 19 / 4 / 9** | **9 / 14 / 10 / 7** |

The columns follow the order pass, partial, justified abstention and fail.
These counts describe the reviewed answers and carry no uncertainty estimate.
The automatic replay found the expected displayed passage or explicit absence
in 98 of 112 rows and the expected source direction in 94. A correct locator
did not establish entailment.

The paper-level patterns give the useful diagnosis. Fader replies repeatedly
transferred the Pareto/NBD dropout timing statement to BG/NBD, even when the
same passage stated the contrast. Li replies often found the previous-month
dummy but confused it with the cumulative ACCTNBR count or called a displayed
definition missing. Gutierrez replies handled the direct page-3 condition more
often, while the second and reader passages lacked the antecedent and Eq. (4)
link. The predeclared response for those contexts was a qualified abstention.
Kalman replies usually used the Gaussian identity correctly in direct and
reversed controls, yet both formats endorsed the opposite approximation claim
in the native reader context despite quoting the identity. McFadden and Train
provided the clearest bounded case. Replies generally preserved the distinction
between dependence across observations and the mixing condition for simulation
draws, with missing-evidence controls usually abstaining.

The transfer therefore repeats the earlier evidence-use failure in several
source domains. It also shows that the failure mode varies with the controlling
distinction. The five papers were visible development examples selected for
accessible source text. The result does not estimate performance on new papers,
human supervision time, or the effect of either response format in isolation.

## Structural decision consistency screen

After the full review, I ran the existing CheckList pair aggregation and DROP
consistency helper on all 112 reviewed rows. The screen compares opposite
claims sharing a paper, context and format. It flags two binary decisions when
both are `supported` or both are `contradicted`. Nonbinary pairs remain
separate observations. The scorer source files were checked against their
pinned hashes before use.

| Format | Opposite-claim pairs | Binary pairs | Same-direction conflicts | Conflicts with a manual review failure | Other failed pairs missed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Separate fields | 28 | 21 | 9 | 9 | 15 |
| Select passage | 28 | 20 | 7 | 7 | 13 |

CheckList and DROP agreed on the pair aggregation. Every flagged conflict in
this archive belonged to a pair that failed the manual source review. The
screen also missed 28 other failed pairs, so it is a useful warning signal
with a large blind spot. It cannot check entailment, citation correctness or
the justification for an abstention. Its result is an optional diagnostic
candidate, not a promoted controller rule. The run record is
`runs/aipostdoc_reuse_closure_2026-12-17/consistency-01.json`.

## Decision and inference status

| Decision | Primary criterion | Veto diagnostic | Main uncertainty | Next justified action | What this result leaves open |
| --- | --- | --- | --- | --- | --- |
| Unattended source decisions | No complete paper block in either format and repeated wrong binary decisions | Unsupported direction, wrong condition, nondecisive citation and false abstention | One greedy run and one unblinded reviewer | Close the candidate for unattended source decisions | A revised instruction or model could behave differently on a held-out bank |
| ResearchAssistant retrieval | Page links and source reopening increased recoverable reference sets | Source edition, page and glyph checks remain required | Retrieval coverage was measured within known papers | Retain retrieval as a separate, inspectable step | Full synthesis and cross-paper disagreement handling |
| Passage selection | More explicit abstentions and automatic locators in this archive | Correct locator coexisted with wrong decisions | The format and instruction changed together | Keep as a development option with review | Any ranking against separate fields |
| Pair consistency screen | It caught all 16 visible same-direction conflict pairs | It missed 28 other failed pairs | The rule uses the paired-claim structure | Use only as a warning and veto prompt for human review | General reliability or entailment detection |

The hard evidence supports rejecting unattended promotion for this use. No
statistical ranking is supported. The differences between formats and papers
are descriptive case observations. Default readiness is absent. A defensible
repair claim needs a newly frozen, source-grounded held-out bank, independent
review, and a predeclared consistency criterion.

## Red-team review and handoff

The strongest alternative explanation is confounding by the bundled prompt,
response format, passage order and paper-specific wording. The transfer also
uses visible development material, so it cannot distinguish a learned remedy
from memorization or task familiarity. The conclusion would be weakened if a
fresh bank with the same source rubric produced complete opposite-claim blocks
and no unexplained decision conflicts under independent review. The weakest
part of this evidence is the single reviewer and one greedy completion per
cell.

The reuse-first program is closed for this local comparison. Keep
ResearchAssistant, page reopening, exact citation resolution and the optional
pair consistency screen as inspectable building blocks with human review.
Do not build a custom source-decision controller from this result. The next
development action is to freeze a separate held-out source bank, define the
repair before seeing its answers, and test whether a non-generative conflict
warning improves review. This work does not accept the independent R1
literature survey, change AI Junior PI mission state, or establish product
readiness.
