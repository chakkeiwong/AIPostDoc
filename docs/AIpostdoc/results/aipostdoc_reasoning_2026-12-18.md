# What changes a research conclusion?

[Master program](../../plans/aipostdoc_reuse_master_2026-12-15.md) ·
[Development plan](../../plans/aipostdoc_reasoning_2026-12-18.md) ·
[Handoff](../reset_memos/aipostdoc_reasoning_2026-12-18.md)

## What to reuse from ProgramFC

[Pan et al., ACL 2023](https://aclanthology.org/2023.acl-long.386/)
describe a planner that separates questions, fact checks and the logic
that connects their answers. Sections 3.2–3.4 describe generation,
execution and voting. Section 4 and Table 1 evaluate binary decisions
on HOVER and sentence-only FEVEROUS development examples with supplied
or retrieved evidence. Table 2 analyzes incorrectly classified examples.
Figure 6 and Appendix C illustrate that applying a relation to the wrong
entity can corrupt an otherwise sensible set of steps. Appendices A
and D describe the comparators and task examples. The limitations
include explicit structure in the claims and the cost of repeated calls.

The [released code](https://github.com/mbzuai-nlp/ProgramFC/tree/5957016c1556dc5a2a6ea92c7b1ab68d289f8911)
has a different generator from most reported experiments, as the README
explains. The generator uses an API. The question module separately asks
for answers and Boolean verification. In `models/program_execution.py`
lines 58–65 map “it's impossible to say” to false and unrecognized answers
to random Booleans. Lines 111–123 split a conjunction and can skip an
unbound argument. Lines 170–204 include random fallbacks on errors
and a binary vote. The evaluation invokes two-class scoring. Such a
vote would turn a missing procedure into evidence against a claim.
We reuse the division of labor. Each model call answers one explicit
subquestion, and a checked operation composes its answers. Missing
information remains unresolved and malformed inputs fail. We did not
execute the upstream code or replicate the paper's scores.

The original public-source survey listed this paper as metadata only.
The [access record](programfc_2026_12_18.json) identifies the inspected
edition and implementation. ResearchAssistant ingested the ACL PDF.
The two-column layout was also checked with Poppler. The initial direct
download failed at sandbox DNS and the trusted retry succeeded.

## Why two forecasting methods treat the same gap differently

Suppose a sensor fails on Tuesday. The team knows Wednesday’s weather
and wants to forecast Wednesday’s reading. Two forecasting studies
agree on one step in training. Both omit the missing reading’s own
likelihood term. But what does each forecasting
network need in order to advance to Wednesday?

For one series, let $z_t$ denote the reading, $x_t$ the known covariates
(including weather) and $h_t$ the recurrent output. Let $t$ denote
Tuesday. Holding the fitted weights $\Theta$ fixed, shift the time
index in [DeepAR, equation (1), p. 4](https://arxiv.org/pdf/1704.04110v3#page=4)
by one step. The update becomes

$$h_{t+1}=h(h_t,z_t,x_{t+1},\Theta).$$

Tuesday’s missing reading leaves an argument of this function empty.
Salinas, Flunkert and Gasthaus fill it with a draw from the predictive
distribution $\ell$ whose parameters $\theta(h_t)$ come from the network
([“Missing Observations”, p. 10](https://arxiv.org/pdf/1704.04110v3#page=10)).

$$\tilde z_t\sim\ell(\cdot\mid\theta(h_t)),\qquad
h_{t+1}=h(h_t,\tilde z_t,x_{t+1},\Theta).$$

During training, Tuesday contributes no observation to the sum in
equation (2), p. 5. Wednesday’s prediction can still depend on the draw
through the recurrent state.

In [Rangapuram et al., Deep State Space Models for Time Series Forecasting](https://papers.nips.cc/paper_files/paper/2018/file/5cf68969fb67aa6082363a6d4e6468e2-Supplemental.zip),
Figure 1 and equation (5) on p. 4 of the long version describe the
DeepState network. Its fitted weights $\Phi$ map the covariate history
to time-varying state-space parameters $\Theta_{t+1}$. Suppressing the
series index, the network update and parameter map are

$$h_{t+1}=h(h_t,x_{t+1},\Phi),\qquad
\Theta_{t+1}=\Psi(x_{1:t+1},\Phi).$$

Every argument is available when the sensor fails. The authors drop
the missing likelihood contribution (p. 6, Remarks). Observed readings
still inform the distribution of the latent state through Kalman
filtering (Appendix A.3, pp. 11–12). There is no Tuesday measurement
to correct that state estimate. Confusing the latent state with the
network output would lead to the mistaken conclusion that the readings
never affect a forecast.

To check either implementation, mask Tuesday’s reading and inspect
the arguments passed to Wednesday’s network update. Masking only the
likelihood leaves the DeepAR input undefined. DeepState already has
the inputs it needs.

A comparison of forecast accuracy would additionally need the same
masks, forecast dates, covariate information and scoring rule, with
known targets for evaluation. DeepAR explicitly omits experimental
results in this setting on p. 10. Neither procedure by itself establishes
a performance ranking. A gap caused by stockouts could also carry
information about demand that a simulated sensor failure would miss.

**Source check.** The printed top product on p. 12 of the DeepState
supplement conditions a factor for $z_t$ on $z_{1:t}$, including the
quantity being predicted. The predictive Gaussian lower on the same
page conditions on $z_{1:t-1}$. By the chain rule, the factors of
the joint density at fixed parameters condition on earlier readings.
The top product is wrong for that factorization. The network comparison
above follows independently from Figure 1 and the remarks on p. 6.
The [DeepAR](../../../tests/project_benchmark/banks/ra_sequential_2026-12-16/source_manifest.json)
and [DeepState](../../../tests/project_benchmark/banks/ra_source_use_2026-12-16/source_manifest.json)
editions are pinned. These claims concern the published descriptions.
The [one-page example](reasoning_lookup_2026_12_18/forecast.pdf) is an authored reference explanation. The model sees
short, prepared descriptions and never receives this explanation.

## Reading, applying and revising a rule

In the port example grain uses dock K, and timber uses R. An exclusive
inspection requirement can name either dock, be absent, or conflict with
another notice of equal authority. Across the two wordings, record orders
and claim directions, 16 answers were decidable and 16 required abstention.
The model received no key. A supplied the original review prompt. B added
the extracted codes, positions and any missing values.

| First review | Correct decisions | Actual abstentions | Exact citations | Both | All six fields |
| --- | ---: | ---: | ---: | ---: | ---: |
| Port A, 32 | 18 | 30 | 12 | 4 | 0 |
| Port B, 32 | 16 | 31 | 8 | 4 | 0 |
| Stations A, 16 | 10 | 10 | 6 | 5 | 1 |
| Stations B, 16 | 11 | 11 | 12 | 8 | 0 |

The four port passes on decision and citation in each arm all involved
missing information. On the decidable cases, A got two decisions right.
B lost both and gained none. Providing the correct codes in the prompt
was insufficient. This comparison also changes length and emphasis.
It cannot tell us which fact, if any, the reader used.

A separate request for the role and value of each record was entirely
correct on 6 of 16 port displays. Applying the equality rule to those
extractions yielded the right decision and evidence on 12 of 32 claims.
Fourteen claims had unusable extractions. Asking once per unique sentence
gave eight correct labels in nine calls. The response to “Dock R handles
timber, while dock K handles grain” was “none”. That one label removed
the only mapping on half the displays. Sixteen of 32 claims were then
unanswerable by the operation. An invalid input does not earn credit
for a warranted abstention.

For the eight omissions, the original answered “unestablished” eight
times. Only three selected the appropriate next check and none passed
all fields. We restored each possible notice, then compared the original
fresh attempt on the corresponding complete display with a reminder of
the actual answer and a neutral note of matched token length.

| Context on the 16 restored displays | Correct decisions | Abstentions | Correct citations | All six |
| --- | ---: | ---: | ---: | ---: |
| Fresh A | 2 | 14 | 8 | 0 |
| Earlier reply visible | 0 | 16 | 3 | 0 |
| Neutral archive note | 0 | 16 | 0 | 0 |

No pair of restored outcomes passed. Removing the earlier answer while
keeping a comparable reminder did not rescue the decision. A specific
effect of persistence in the earlier answer is unsupported. Both prompts
could have made the original uncertainty salient.

### When does incomplete coverage matter?

Every registered station reports either a pass or a failure. Let $n$
be the register size, $r$ the number of distinct registered stations
reporting, $f$ observed failures and $u$ unseen failures. With
$0\le u\le n-r$, total failures range from $f$ to $f+n-r$.
For three observed passes in a register of four, $u=0$ and $u=1$
are both possible. Either definitive verdict on universal success is
unwarranted. If the register size is missing, even the number of
outstanding results is unknown. One observed failure, however, refutes
universal success regardless of the remaining reports.

| Display, four variants per row | Correct judgments A | Correct judgments B | Required response |
| --- | ---: | ---: | --- |
| Four passes out of four | 0 | 0 | Accept universal success for this register and week |
| One failure among three reports | 4 | 4 | Reject universal success |
| Three passes out of four | 2 | 3 | Obtain the outstanding result |
| Three passes with no size | 4 | 4 | Obtain the register size |

The opposite claim was scored in its own direction. B retained five
decision-and-citation pairs and gained three. It lost A's sole complete
answer, which concerned a missing register. Two of B's rejections
differed only in the proposed action. Treat these as action mismatches.
[Z3 via MathDevMCP](../../../tests/project_benchmark/banks/reasoning/coverage_checks.json)
checked both implications in all four states. The offline replay verifies
the premises and integer counterexamples, then computes the range and
examples directly. The regression independently enumerates binary
completions for register sizes one through six. These checks assume the
report counts refer to distinct members of the register.

### How much evaluation can be automated?

The [declarations](../../../tests/project_benchmark/banks/reasoning/)
encode two subjects, assignment forms, codes, exclusive rules, the
authority convention and the opposite claims. The checker can recover
the decision, citation positions, scope and whether to check compliance,
request a rule or resolve a conflict. For the additional data-use
example the author supplies no menu of answers. It requires the same
logical operation. The author still specifies that the policy is
exclusive and which sentences express each fact.

| Subject | Original cases | Distinct orderings including originals | Add a rule | Remove a rule | Invalid inputs rejected |
| --- | ---: | ---: | ---: | ---: | ---: |
| Port | 32 | 384 | 16 | 32 | 9 |
| Observatory | 64 | 768 | 32 | 64 | 9 |
| Research cohorts | 64 | 768 | 32 | 64 | 9 |

Every original, permutation and revision passed the structured checks.
Each set of 24 orders occurs twice because the design already includes
reversed displays. The 240 additions and removals include all 16 port
restorations. The checker explicitly rejected unknown phrasing, ambiguous
or repeated assignments, duplicate notices, changed claims and malformed
inputs. This is regression coverage on a declared language. The computed
actions are authored categories. The checker has no basis to judge a
novel research recommendation, natural prose or the completeness of a
new subject's literature.

## Can the search find the premises without the supplied summaries?

We gave the existing ResearchAssistant ranker both papers separately.
For each it searched the full indexed text without a reference page or
quotation. The broad question asked how a missing target affects the
next recurrent input and the likelihood. The alternative spent one
search on the input and one on missingness in the objective. Both
requested two passages per paper in total. Splitting the question uses
twice as many searches. The [record](reasoning_lookup_2026_12_18/lookup.json)
includes the exact questions and results for both catalogue orders.

The reference contains six pieces of evidence. Four establish the
mechanism, the network update and the treatment of a gap in each
paper. The other two concern filtering and the lack of reported DeepAR
gap experiments. The six occur on five distinct pages.

| Input to the check | Distinct pages opened | Core locations | All locations |
| --- | ---: | ---: | ---: |
| Broad question, excerpts only | 0 | 2/4 | 2/6 |
| Split questions, excerpts only | 0 | 1/4 | 1/6 |
| Broad question, linked pages | 3 | 2/4 | 2/6 |
| Broad question, links and two neighbors on each side | 11 | 3/4 | 3/6 |
| Split questions, linked pages | 4 | 4/4 | 5/6 |
| Split questions, links and two neighbors on each side | 17 | 4/4 | 5/6 |
| Split questions, linked pages and the follow-up below | 5 | 4/4 | 6/6 |
| Both articles | 25 | 4/4 | 6/6 |

The broad search linked to DeepAR pp. 3–4 and twice to DeepState p. 6.
The split searches linked to DeepAR pp. 4 and 10 and DeepState pp. 4
and 6. Opening those pages matters. An excerpt mentioning a missing
target can end before the paper explains what to do with it. Even
visiting two neighbors per side did not recover the filtering step.

DeepState p. 6 begins mid-sentence with “filtering algorithm.” Searching
for that phrase returned pp. 6 and 12, adding just one new page.
Searching instead for the known heading “Likelihood computation”
returned pp. 5 and 11 and required the neighboring page to reach p. 12.
Both catalogue orders gave these locations. The search phrase was
chosen after reading the source. The test therefore establishes
recoverability with that extra instruction. The assistant still needs
to identify an unsupported explanation and choose a useful search
independently. The phrase checks do not validate the printed equations.

The [first lookup](reasoning_lookup_2026_12_18/initial.json) and
[follow-up](reasoning_lookup_2026_12_18/study.json) used the same
pinned ResearchAssistant revision and Poppler 22.02.0. Each succeeded
in under a second of recorded local work and replayed. The local check
compared all 314 and 402 indexed passages with their PDF offsets. The
portable test checks the recorded choices, editions and arithmetic.
It rejects swapped papers and wrong pages. Repeating the search itself
requires the saved libraries and ranker.

## Can the reader make and revise the comparison?

On each of 32 displays the reader received four short, prepared records,
with either both relevant procedures, DeepAR alone, DeepState alone
or neither. Two wordings, two orders and two claim directions give eight
uses of each condition. The focused prompt asked for the mechanism
first and explicitly directed attention to direct inputs and likelihood.
The change bundles instruction and response order.

| Description visible | Correct decisions A | Correct decisions focused | Correct decision and citations A | Correct decision and citations focused |
| --- | ---: | ---: | ---: | ---: |
| Both | 6 | 6 | 0 | 0 |
| DeepAR only | 1 | 0 | 0 | 0 |
| DeepState only | 2 | 0 | 2 | 0 |
| Neither | 3 | 1 | 0 | 0 |
| Total | 12 | 7 | 2 | 0 |

Neither prompt produced a complete answer. For decisions the focused
prompt retained five, lost seven and gained two. It lost both correct
decision and citation pairs. It made unsupported decisions on 23 of the
24 incomplete displays, compared with 18 for A. On the eight complete
displays A selected the correct mechanism seven times and the correct
limit twice. The focused prompt did so three times and zero times,
respectively. Extra instructions did not establish dependable use of
the evidence.

For example, in the first display, records 2 and 4 described the
procedures. A identified the mechanism but cited 2 and 3. Record 3
described a seven-day evaluation. The answer said only DeepAR was
specified, then requested DeepAR. On rows 18 and 22 the DeepState
description alone was present. A correctly abstained and cited it.
Both answers nevertheless claimed that the update rules establish
higher accuracy for DeepState. Neither the source nor the stated
inference supports that ranking.

The existing [consistency check](../../../tests/project_benchmark/consistency_audit.py)
flags an uncited binary verdict or a conclusion that conflicts with the
chosen verdict. It needs no key for that operation. It flagged nine
of the 32 A replies and six of the 32 focused replies. The remaining
23 and 26 replies still failed review. These are exploratory counts
after inspecting replies.

### What follows from changing one equation?

The [fictional report](../../../tests/project_benchmark/banks/reasoning/forecast_report.json)
specifies that Cedar uses $F(h_t,x_{t+1},y_t)$ and Pine uses
$G(g_t,x_{t+1})$. The team supplies a draw only when an input is missing
and requires it in that case. Removing $y_t$ from $F$ makes the draw
unnecessary for either method. Removing the draw rule instead leaves
Cedar's treatment unknown. Pine still needs no replacement. Both
methods omit the likelihood term, and no accuracy comparison has been
conducted.

First replies were entirely correct on both the original and the
paraphrase, in both orders. Neither order passed the change or the
omission. In row 3 the reader assigned the draw to Pine despite no
change to its equation. In row 7 the reader retained its entire earlier
answer. The two likelihood and accuracy answers were correct in all
eight replies. No original, paraphrase and change triple passed.

The new internal check compared the two selected actions with the
reader's own equality answer. It caught the two omissions and missed
both changed-equation errors. No correct reply triggered a warning.
Recomputing the first four answers from the displayed arguments and the
stated rule agreed with the key on all eight displays. The regression
tested either, both or neither equation requiring a target, with three
policies in both orders. It also rejected malformed equations, altered
subjects and duplicated definitions. This calculation recognizes a
declared vocabulary. The fixed names, sentence forms, possible policies
and interpretation of a direct input are supplied by the author.

## Does the answer format explain the failures?

The same 32 port displays received the inherited empty system message
and the instruction embedded in the Qwen model. A short version asked
only for the verdict. It omitted the citation request, advice and
choice lists, so the change includes more than output length.

| Port condition | Decidable correct, 16 | Warranted abstentions, 16 | Total correct, 32 | Abstentions, 32 |
| --- | ---: | ---: | ---: | ---: |
| Full A, empty system | 2 | 16 | 18 | 30 |
| Full, embedded instruction | 0 | 16 | 16 | 32 |
| Decision alone, empty system | 6 | 15 | 21 | 20 |
| Decision alone, embedded instruction | 4 | 14 | 18 | 20 |

Under the empty system, shortening the request kept 16 decisions right,
lost two and gained five. With the embedded instruction, it kept 14,
lost two and gained four. Changing the system text alone with the short
request kept 16 and lost five while gaining two. Neither version was
reliable. The short prompt cannot establish whether the model could
justify its decisions.

For the 16 original-wording displays we also removed the JSON grammar
while keeping the short instruction. Every reply ended normally. Each
included a Markdown code block followed by an explanation. The study
required a single JSON object and prohibited extracting a decision from
other text. All 16 failed the format check, leaving zero scorable
decisions. We cannot infer that all 16 decisions were wrong. The
[raw replies](reasoning_2026_12_18/answers.jsonl) preserve the extra text.

## Bounded closeout at 07:10 Shanghai on 19 December

Inference closed at 07:10 Shanghai, within the planned one-hour validation reserve. The complete queue used 600 sequential CPU calls across 21 frozen stages and
9892.35 recorded model seconds. It used the pinned Qwen2.5-7B-Instruct Q4_K_M
runtime, six CPU threads, greedy decoding, and intentionally hidden GPU devices.
The complete replay is in
[`reasoning_2026_12_18/`](reasoning_2026_12_18/). It preserves the manifests,
prompt and answer hashes, raw answers, compact case table, scores, and relation
checks. The final eight name-swapped controls were valid on all eight calls.

The trusted repository regression run passed 1841 tests, skipped five tests by
their existing markers, and passed 16 subtests. The earlier sandbox run reported
four failures in pre-existing AF_UNIX socket-pair tests because the sandbox
denied `sendall`. A trusted rerun passed those tests. The focused reasoning suite
passed 40 tests after the grounding repair.

### Evidence and decision status

| Decision | Primary criterion | Veto or limitation | Next justified action | What this does not establish |
| --- | --- | --- | --- | --- |
| Reuse-first master program | The declared stages, independent keys, raw calls, replay and reports are present | The model comparison is one bounded development bank | Reuse the runner and add one independently keyed unseen topic | General research autonomy or a default model choice |
| Explicit calculation on checked records | The port and observatory parsers pass every authored permutation, rule revision and invalid-input check | The language, relation and authority convention are authored | Require an independent parser or authored fact check before composing an answer | Open-topic semantics or novel recommendations |
| Model fact extraction | Port role extraction was exact on 14 of 18 calls and observatory roles on 17 of 22. Paper facts were exact on 19 of 20 and report facts on 21 of 24 | A syntactically valid wrong label can still produce a wrong calculation | Use the new `certified` and `safe` counters and abstain when the display parser disagrees | Reliable extraction in an unfamiliar discipline |
| Model reasoning and revision | Full six-field replies had no complete port answer, four exact observatory answers out of 64 in arm A, three out of 64 in arm B, no exact paper answer, and four exact report-propagation answers out of eight | Differences are descriptive and are not a ranking | Keep the full reader under review and test a targeted repair on a new topic | Scientific correctness, generalization or human-readable authorship |
| R1 literature survey | The study supplies a bounded behavioral diagnostic and a reproducible handoff | Whole-document reader and PI verdicts remain outstanding | Keep R1 open and the no-build gate active | Acceptance of M17 or authorization to build a model |

| Inference status | Finding |
| --- | --- |
| Hard case-level screen | The full reader failed the all-field criterion on every port and paper case, and passed only 4 of 64 observatory A cases, 3 of 64 observatory B cases, and 4 of 8 report-propagation cases. This rejects unattended use on these banks. |
| Statistically supported ranking | None. One model, one deterministic decoding configuration and authored related variants do not support a population ranking. |
| Descriptive differences | Short-answer and fact-extraction scores vary by task and format. They are descriptive diagnostics for this runtime and bank. |
| Default readiness | Not evaluated. No model or prompt default is promoted. |
| Evidence needed next | Freeze one independently keyed unseen topic before generation, test at least one additional reader or model under the same conditions, and retain source-grounded human review for free-form synthesis. |

**Post-run red team.** The strongest alternative explanation is that the
choice-based response schema, small 7B quantized model and tightly authored
fictional vocabulary drive these failures. The short-form gains are consistent
with format burden. The weakest evidence is transfer beyond these topics and
this one runtime. A result that would change the conclusion is a preregistered,
independently keyed unseen-topic run where the reader identifies the necessary
facts, handles contrary and missing evidence, revises under a changed premise,
and supplies complete source citations and qualifications across paraphrase and
order variants. A pass on one topic would establish only bounded transfer.

The decision-only controls were easier than the full task. Port short replies
were correct on 21 of 32 cases with the empty system and 18 of 32 with the
embedded system. The paper short arm had 25 of 32 correct decisions. These are
format and interface diagnostics. They do not repair the missing explanations,
citations, scope and limits in the full task.

The critical review found that the first replay treated every syntactically valid extraction as usable. A label can fit the output schema and still contradict the displayed record. The repair adds a record-grounding check before treating the computed result as safe. It does not alter model prompts, raw answers, or first-attempt scores.

The new grounding repair is deliberately narrow. `replay_reasoning.py` now
distinguishes a syntactically usable extraction from one that matches the
reference parser applied separately to the displayed records. The parser and
its vocabulary are authored for this bank, so this check does not validate
interpretation on an unfamiliar subject. On the port bank the parser-based
operation is safe on 32 of 32 cases, while the model extraction arm is safe on
12 of 32. The single-sentence route is safe on 16 of 32. On the observatory bank
the parser is safe on 64 of 64, the single-sentence route on 48 of 64, and the
role route on zero of 64. A safe result requires both a valid operation and an
independent grounding match. The wrong labels and the resulting unsafe
calculations remain in the archive for diagnosis.

This closes the bounded engineering question of how to prevent a checked
operation from silently promoting an unverified extraction. It does not close
the research question of whether a reader can discover the right facts, choose
the right decomposition, or write a defensible synthesis on a new topic. The
appropriate product status is therefore **development capability with explicit
limits**, while R1, scientific question selection and model construction remain
open.

