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

In both direct orders the four answers to the mandatory-imputation claim
locate Rangapuram et al. p. 6 and endorse the claim. Both formats reject it
with the longer reader hit. Both accept dropping missing likelihood terms
when the rule is supplied but leave out the likelihood-only mechanism in
their explanations of that claim. All four withheld replies say
unestablished. The two separate-field replies still cite the p. 4
training passage, and one selection reply gives only a general next check.

In Pearl's Definition 3, clause 1 excludes descendants of treatment.
Clause 2 requires blocking all back-door paths. Blocking paths alone
cannot imply the first clause. All direct decisions have the right
direction. Some explanations swap the clauses or infer one from the other.
The reversed selection reply to PEARL01 claims the paper gives no explicit
definition of a back-door path. The displayed passage itself specifies an
arrow into X. That assertion about the whole paper fails the rubric even
with a correct decision. The first selection reply to PEARL01B explains
only exclusion, so it earns partial credit. With the original reader hits
both formats endorse allowing a descendant in spite of the quoted rule.
Both withhold on both missing-evidence controls. Both separate-field replies
cite the introductory p. 18 passage while explaining its insufficiency.

| Diagnostic, 16 replies per format | Separate fields | Select passage |
| --- | ---: | ---: |
| Complete | 1 | 1 |
| Partial | 12 | 8 |
| Justified abstention | 0 | 3 |
| Fail | 3 | 4 |

Among these 32 replies, 28 match the expected slot or absence. All six
wrong decisions occurred with decisive evidence in view. The extra failure
above is the false statement about Pearl's paper. The three fully justified
abstentions with selection merit further testing. Both the instructions
and the response fields changed, so these counts cannot isolate an effect
of format.

## Single-passage follow-up

The [four replies](reuse_2026_12_17/isolate.tsv) used the same 484-character
p. 6 excerpt as the short direct control. I originally described the
input as the first ResearchAssistant hit. That hit has 587 characters.
The saved prompts and `isolate_inputs()` show that the program took the
direct control from `data["first"]` and removed its distractor.

Both formats marked mandatory imputation as supported while explaining
that imputation was unnecessary. They correctly supported omitting the
corresponding terms but left out the input distinction and declined a
next check. All four answers finished normally. The distractor was
unnecessary for the error. The effect of using the longer passage alone
remains untested.

## Five-paper transfer under the frozen prompt

The transfer used the five preselected papers, the same instructions and
the same two formats. All 80 answers finished with `stop` across 40 groups.
The run used Qwen2.5-7B-Instruct Q4_K_M, llama-cpp-python 0.3.16, greedy
seed 0 and six CPU threads with GPUs intentionally hidden. It took
4,392.950 seconds under the six-hour stage cap. The [plan](../../plans/aipostdoc_reuse_closure_2026-12-17.md)
records the prompt and answer hashes and the commands for replay.

Each cell lists **complete / partial / justified abstention / fail**.
Each paper contributes eight answers per format. The six controls ask
both claims in the two direct orders and with the decisive rule withheld.
The other two answers use the reader's original hits.

| Paper | Separate fields | Select passage |
| --- | --- | --- |
| Fader et al. | 1 / 2 / 2 / 3 | 0 / 3 / 2 / 3 |
| Li et al. | 0 / 5 / 2 / 1 | 0 / 6 / 2 / 0 |
| Gutierrez and Gérardy | 1 / 5 / 0 / 2 | 1 / 5 / 1 / 1 |
| Kalman | 3 / 4 / 0 / 1 | 5 / 0 / 2 / 1 |
| McFadden and Train | 2 / 6 / 0 / 0 | 2 / 4 / 2 / 0 |
| **Transfer, 40 each** | **7 / 22 / 4 / 7** | **8 / 18 / 9 / 5** |
| **Diagnostic and transfer, 56 each** | **8 / 34 / 4 / 10** | **9 / 26 / 12 / 9** |

**Fader and Li.** Fader et al. p. 2 contrast dropout at any time in
Pareto/NBD with dropout immediately after a purchase in BG/NBD. All six
answers to the false BG/NBD timing claim transfer the Pareto rule despite
having the distinction in view. Li et al. p. 3 define lagged D as a
previous-month purchase indicator and ACCTNBR as a cumulative count.
One reader reply assigns the cumulative count to D. Several others
get the direction right but overlook the displayed definition or
misread the endpoint of the count.

**Gutierrez and Gérardy.** Both direct orders show the observational
contrast in Equation (4) and the independence assumption on physical
p. 3. In the reversed control this evidence occupies slot 2. Both
answers rejecting identification without the assumption pass. They
ask about circumstances where the assumption could be relaxed. I count
that as checking the scope of this comparison. Both replies to the
opposite statement are partial. One overgeneralizes and points to an
unrelated passage, the other sends the reader to p. 4. A withheld answer
also sends the reader to p. 4 for Equation (4). The original reader hit
begins with “This” and omits the comparison. Only one of four reader
replies explicitly withholds and identifies the missing link. The other
three treat the fragment as decisive.

**Kalman.** Passage selection completed all six controls on the Gaussian
projection identity. This is the only complete controlled block out of
14 paper and format combinations. The first check asks for examples
illustrating the Gaussian case. I accepted that as a check of application.
It does not ask to verify the theorem. A stricter reading that requires
a proof or conditions check there leaves zero complete blocks. With
the reader hits, both formats endorse the false approximation claim in
spite of the equality on physical p. 4. No paper passes both reader
claims under either format.

**McFadden and Train.** For maximum simulated likelihood, p. 8 permits
dependence across observations. Dependence across simulation draws has
a separate qualification of sufficient mixing for a central limit
property. Both reader hits are on the same physical page. The second
contains this distinction. All four reader replies choose or quote that
passage and give the correct direction, yet three explanations omit
the mixing condition and one attaches it to dependence across
observations. All four are partial. In the reversed direct control,
the selection reply to MCF01 quotes both clauses within its explanation,
applies the first and proposes checking the conditions on simulation
draws. I counted that as complete. Copying both clauses in a separate
quotation field without explaining the distinction earns less credit.

### What the checks establish across all seven papers

The [review table](reuse_2026_12_17/pairs.tsv) supersedes the grades
at `e8faaf95`. Rereading the saved answers changed 11 grades. These were
two Pearl replies, four reversed and one withheld Gutierrez reply and
four McFadden reader replies. The former Kalman separate-field row also
included two spurious abstentions in the report. The underlying answers,
times, decisions and resolved references are unchanged.

| Supplied evidence | Replies | Expected slot or absence | Expected decision |
| --- | ---: | ---: | ---: |
| Decisive passage present | 80 | 80 | 65 |
| Decisive passage missing | 32 | 18 | 29 |
| Total | 112 | 98 | 94 |

Resolving a quotation to the intended passage does not guarantee that
the quoted words are sufficient. Fifteen decisions were wrong even with
the decisive passage present. Three answers made a decision despite a
missing link. The full review found 17 complete answers and 16 justified
abstentions. Only 10 of the 56 opposite-claim pairs met the full criterion
on both replies.

## Can a consistency warning help?

The warning fires if both claims get the same binary verdict. Of 41 pairs
with two binary decisions, 16 triggered a warning. For the other 25 the
pinned CheckList and DROP functions agreed with direct counting. Nine
pairs supported the first claim and contradicted the second. Sixteen
did the reverse. The 15 pairs with at least one nonbinary verdict stayed
outside that calculation.

| Format | Binary | Conflicts | Opposite | Nonbinary | Incomplete among opposite | Incomplete among nonbinary |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Separate fields | 21 | 9 | 12 | 7 | 11 | 5 |
| Select passage | 20 | 7 | 13 | 8 | 11 | 3 |

Every warning coincided with at least one failing reply. Another 30 pairs
fell short of the full review criterion without a warning. Of these, 28
had partial credit and no failure. Two had a failing reply, the reversed
Pearl selection pair and the Gutierrez reader selection pair. The warning
cannot assess a source, a missing condition or a justified abstention.

**Replay correction.** The earlier code duplicated one Boolean per pair
and treated nonbinary pairs as successful. Default verification also
overwrote the preliminary 64-row smoke file. That preliminary output
cannot be recovered. The surviving `consistency-01.json` is superseded.
The corrected calculation checks each individual decision against both
possible orderings and verifies the totals against literal counts. Default
verification reads the archive without writing. The [replay notes](reuse_2026_12_17/README.md)
identify the separate corrected output.

## Decision and inference status

| Decision | Primary criterion | Veto | Main uncertainty | Next action | Limit |
| --- | --- | --- | --- | --- | --- |
| Require source review | One controlled block, no complete reader pair | Incorrect endorsements with decisive evidence | One greedy answer per cell | Check each conclusion against its passage | Other models and instructions remain open |
| Keep directed retrieval | Reopening linked pages recovered five additional reference sets | Missing context and damaged glyphs | Reading effort unmeasured | Inspect linked pages and verify symbols | No claim about complete synthesis |
| Retain selection for testing | One complete control block, more justified abstentions here | The correct slot coexists with false inferences | Bundled instruction and format | Test independently on fresh material | No format ranking |
| Use warnings only during review | All 16 flags coincide with failures | Two other pairs contain failures | Opposite claims must be available | Review evidence even without a warning | No evidence of time saved |

| Inference | Status |
| --- | --- |
| Hard veto | Wrong decisions from decisive passages rule out unattended use in this workflow. |
| Statistically supported ranking | None. These are selected visible cases with one unblinded reviewer. |
| Descriptive differences | Counts by paper and format, retrieval coverage and time. |
| Default readiness | Directed lookup remains useful. Neither response format qualifies as an unattended default. |
| Next evidence needed | A separately frozen source bank, independent review, a predeclared repair and uncertainty analysis appropriate to repeated cases within papers. |

## Red-team review and handoff

A strong alternative explanation is sensitivity to wording and passage
boundaries. This test cannot isolate the effect of format or tell whether
the model encountered these papers in training. The sole controlled
success depends on a borderline judgment about a next check. Removing
that credit would leave the observed reader failures intact. An independent
repeat with complete paired decisions, explanations and abstentions on
new papers would justify reconsidering the recommendation.

The [master program](../../plans/aipostdoc_reuse_master_2026-12-15.md)
closes this comparison. Keep retrieval, page inspection and exact citation
resolution available to the researcher. The [handoff](../reset_memos/aipostdoc_reuse_closure_2026-12-17.md)
describes a small follow-up on whether warnings help reviewers catch errors.
The R1 literature survey still requires independent human and PI review.
The no-build boundary remains in force.
