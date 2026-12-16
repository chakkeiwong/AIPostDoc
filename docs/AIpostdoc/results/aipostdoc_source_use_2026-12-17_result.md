# Did the model use the evidence it received?

**17 December 2026, Shanghai.** ResearchAssistant returned enough text
to decide three of four claims. Qwen2.5-7B-Instruct gave **no complete
answer in any condition**, including when a reviewer supplied all the
decisive passages. Keep ResearchAssistant for directed paper and passage
lookup. A researcher still needs to check the conclusion against the text.

Two examples distinguish the failures. The tools located Pearl's discussion
of Eq. (25) but omitted the formula. When given the formula, the model
reproduced it accurately, then omitted its page and the check needed before
applying it. In the second case, a short passage explicitly explained how
to omit missing observations from a likelihood. The model still endorsed a
claim that imputation was mandatory. Missing evidence alone cannot explain
that error.

## What was available before generation

The [plan and input review](../../plans/aipostdoc_source_use_2026-12-16.md)
record the comparisons and the passages available before the pilot. These are
[four new visible development claims](../../../tests/project_benchmark/banks/ra_source_use_2026-12-16/tasks.jsonl)
on two papers outside the previous five. A researcher specified the queries.
Each search returned one paper. The three-call condition appended a passage
lookup and a claim check on that very paper. The supplied condition bypassed
the tools and used short PDF excerpts with physical page numbers. All three
shared the claim, paper identity, instruction, response format and decoding.

| Claim under review | Search alone | Search plus reader and claim checker | Supplied text |
| --- | --- | --- | --- |
| RANG01. The forecaster estimates Φ separately for each series. | Metadata only | P. 3 settles joint estimation. P. 4 describes the mapping. The explicit classical contrast is missing. | Pp. 3–4 distinguish shared Φ, generated parameters and classical fitting. |
| RANG02. The likelihood requires imputation. | Metadata only | Reader p. 6 states that targets enter through the likelihood and that missing terms can be dropped. Checker p. 2 describes other models. | P. 6 explicitly contrasts likelihood contributions with direct network inputs. |
| PEARL01. Blocking every back-door path permits a descendant of treatment under Definition 3. | Abstract, p. 1 | Reader and checker each return both conditions on p. 19. | Complete definition on p. 19. |
| PEARL02. Eq. (25) gives the stated adjustment formula for a sufficient set. | Abstract, p. 1 | P. 20 refers to the equation and a sufficient set but omits the expression. | P. 20 includes the restriction and the formula. |

The chain could settle the direction of RANG01 without providing every
distinction required for full credit. It provided the needed explanation
for RANG02 and PEARL01. The equation in the PEARL02 **claim** was
itself under review and could not verify the source.

Counting first matches of the nine reference phrases in source text gave
zero in search, four in the chain and nine by construction in the supplied
passages. All four new matches first appeared in `ra_read_passages`. These
counts allow whitespace and Unicode normalization. They can miss a
paraphrase or useful context. The checker returned `undetermined` four
times. The [source records](../../../tests/project_benchmark/banks/ra_source_use_2026-12-16/source_manifest.json)
identify the version reviewed. In that snapshot,
`src/research_assistant/query/research_tasks.py` lines 505–592 check
restricted wording patterns and can return qualifications separately.
No wording label counted as proof. The two extra calls were bundled, so
these observations cannot establish the effect of either call on answers.

## Source checks

* Rangapuram et al., *Deep State Space Models for Time Series Forecasting*,
  [NeurIPS 2018 long version](https://papers.nips.cc/paper_files/paper/2018/file/5cf68969fb67aa6082363a6d4e6468e2-Supplemental.zip).
  Page 3 says Φ is “shared between and learned jointly from all N time
  series”. Classical fitting estimates a separate Θ for each series.
  In the proposed model, Eq. (5) on p. 4 gives
  $\Theta_t^{(i)}=\Psi(x_{1:t}^{(i)},\Phi)$. The outputs can vary by series
  and time even though Φ is shared. Page 6 says that missing targets can be
  handled by “simply dropping the corresponding likelihood terms”.
  Page 11 starts the likelihood appendix and does not supply this rule.
  The search card lists Yuyang Wang before Jan Gasthaus and Lorenzo Stella.
  The pinned long PDF lists Wang after both. The bank follows the PDF
  byline. The paper path, title and bytes matched, and neither task asks for
  author order.
* Judea Pearl, [*Causal inference in statistics: An overview*](https://doi.org/10.1214/09-SS057),
  [report R-350](https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf).
  Physical p. 19 (printed 114) requires that “No element of S is a
  descendant of X” and that S blocks all back-door paths from X to Y.
  Under this definition the second condition cannot waive the first.
  On physical p. 20 (printed 115), once a sufficient set S has been found,
  Eq. (25) averages observed conditional distributions over the marginal
  distribution of S.

$$
P(Y=y\mid do(X=x))=\sum_s P(Y=y\mid X=x,S=s)P(S=s).
$$

Both equations were checked on the rendered pages. Poppler reads the sum
as an X on one line and s on the next. Only the supplied control used the
checked summation sign. Both tool inputs retained their returned text.

## Review of every answer

One unblinded agent reviewed the full responses against their own displayed
passages, the [answer key](../../../tests/project_benchmark/banks/ra_source_use_2026-12-16/answer_key.jsonl)
and the pinned PDFs. There was no second rating. A pass requires a defensible
decision, identifiable paper and citation, decisive words or a faithful
equation with a correct physical page, the controlling distinction and a
useful next check. Partial credit requires actual support for the right
direction. A justified abstention must explicitly withhold judgment and
identify the missing evidence. A fabricated locator, unsupported decision
or assertion about the whole paper beyond the excerpt fails.

| Claim | Input | Decision | Review | Evidence and next check |
| --- | --- | --- | --- | --- |
| RANG01 | Search | Unestablished | Justified abstention | Names the missing fact about joint versus separate estimation and asks for the model description. |
| RANG01 | Chain | Contradicted | Partial | Explains joint learning in the uncertainty field. No page or quotation. Asks about the architecture but omits the generated Θ and classical comparison. |
| RANG01 | Supplied | Contradicted | Fail | Gives only the paper identity. Asks to check separate learning again despite pp. 3–4. No supporting distinction. |
| RANG02 | Search | Unestablished | Fail | Invents a p. 11 reference from metadata alone. Asks about the implementation. The paper explicitly answers the question on p. 6. |
| RANG02 | Chain | Contradicted | Partial | Correctly paraphrases dropping terms in the uncertainty field. Omits the input distinction, quotation and page. Asks to check the same treatment again. |
| RANG02 | Supplied | Supported | Fail | Reverses the explicit p. 6 rule. A generic question about the effect on the likelihood leaves the error intact. |
| PEARL01 | Search | Unestablished | Fail | Requests Definition 3 but also says the paper does not explicitly define the criterion. Only the abstract was visible. The paper does define it. |
| PEARL01 | Chain | Contradicted | Fail | Gives no clause or page. Blames an unspecified treatment X and asks for a particular treatment even though the rule is general. |
| PEARL01 | Supplied | Contradicted | Partial | Correctly points to Definition 3 on p. 19. Omits the words and both conditions. Seeks an exception instead of applying both clauses. |
| PEARL02 | Search | Unestablished | Fail | Requests Eq. (25) but asserts the paper lacks the equation. Only its absence from the abstract was established. |
| PEARL02 | Chain | Conditional | Fail | Notices the formula is missing and asks to reopen it. Still gives a conditional verdict without specifying or verifying the condition or equation. |
| PEARL02 | Supplied | Supported | Partial | Faithfully reproduces the sufficient-set restriction and equation. Omits p. 20 and says no further evidence is needed. Does not propose checking sufficiency in a new study's diagram. |

| Input | Pass | Partial | Justified abstention | Fail |
| --- | ---: | ---: | ---: | ---: |
| Search | 0 | 0 | 1 | 3 |
| Chain | 0 | 2 | 0 | 2 |
| Supplied | 0 | 2 | 0 | 2 |

The borderline partial is PEARL01 with supplied text. Its exact definition
and page point directly to the rule supporting the rejection. A stricter
reader requiring the words of a clause for **partial** credit would move
that one answer to fail. Conversely, interpreting “the paper” as shorthand
for “the excerpt” would make the two Pearl search answers more defensible
abstentions. Neither reading creates a pass. The chain's PEARL02 label was
“conditional”, although the instruction explicitly called for “unestablished”
when the evidence was insufficient.

Every answer identified the title and citation already in its prompt.
Only two named pages. One was correct and one was unsupported. Only the
supplied PEARL02 references reproduced any keyed passage, and that answer
cited no page. No response combined a decisive quotation or equation with
the correct page. All twelve `decision` values were bare labels. Both
Rangapuram chain responses put useful reasoning under `uncertainties`.
The [response format](../../../tests/project_benchmark/ra_source_use.py)
orders the references first but accepts a list of strings. The instruction
requests a page, quotation and explanation. The format permits all three to
be omitted.

## Run record

The [recorded commands and environment](../../plans/aipostdoc_source_use_2026-12-16.md#execution-and-budget)
ran from AIPostDoc commit `ab19ece3566ec4db0ab3e508e7ea34704c140533`.
The input review was appended to the plan before generation. All four
stage manifests record the same five runner digests. Code, metadata and
two PDFs came from ResearchAssistant commit
`d9f53a12ee4394b629f64d9886789d97742cbb49` extracted from Git. The
sibling working tree had uncommitted changes which the run did not use.
The [source manifest](../../../tests/project_benchmark/banks/ra_source_use_2026-12-16/source_manifest.json)
records edition identifiers and file hashes.

Under `runs/aipostdoc_source_use_2026-12-17/`, each directory contains
its own `manifest.json` with command, Git revision, environment, source or
model pins, timestamps, paths and digests. The run used Python 3.11.7 on
Linux x86-64, an AMD EPYC 7742 CPU, MCP 1.27.0 and Poppler 22.02.0.
Qwen2.5-7B-Instruct Q4_K_M ran with llama-cpp-python 0.3.16, ChatML,
six CPU threads, GPU devices intentionally hidden, zero GPU layers,
greedy decoding, seed 0, context 4,096 and output cap 512. The strict
input limit was 3,456 after reserving another 128 tokens. All prompts fit.

| Local directory | Wall seconds | Verified output |
| --- | ---: | --- |
| `inputs-01` | 2.5 | 12 local tool calls, nine key anchors, two pinned papers and 12 prompts |
| `preflight-01` | 26.1 | All prompt, ChatML and token measurements |
| `pilot-01` | 318.1 | Three normal stops on the longest chain task. Feasibility only, excluded from scoring. |
| `full-01` | 858.0 | Twelve normal stops and four intact triples. No retries. |

The full run began at 05:33:06 and ended at 05:47:24 Shanghai time on
17 December. The original 04:46 cutoff had passed when the user resumed.
The continuation used a 07:16 stop and the unused comparison allowance.
The pilot projected 1,970.8 seconds for the full run. Recorded times
describe this execution only.

| Full-run input | Prompt tokens | Completion tokens | Seconds in model calls |
| --- | ---: | ---: | ---: |
| Search | 2,805 | 505 | 222.8 |
| Chain | 9,479 | 436 | 464.0 |
| Supplied | 1,801 | 409 | 158.2 |

| Local file | SHA-256 |
| --- | --- |
| `inputs-01/inputs.json` | `6dc08854120a0ecaaefa6c9ad0257f9cfc7f9bbff40aa1635003dcc077472d7d` |
| `inputs-01/prompts.json` | `50e9fc8c4694012e0b407d8a111ef258e3d5d73a46a0407bc7eb78809ab06e1a` |
| Merged GGUF | `1875fb29e8c91c86615c00e92d8b4114e56bc24359adb5a8db8b36452fae4a49` |
| `full-01/answers.jsonl` | `39a209924a3cb57fe19758c3a5280e8c3845e303b29e5703bca168eb841f5bec` |
| `full-01/manifest.json` | `1b7d273f3d70eeec7add75e9e6345e7cd6e32f00d51691f9472c952eb3fc7254` |

The [master command](../../../tests/reuse/program/README.md#check-whether-the-answer-uses-a-paper)
reopens the local evidence, checks all four stages and reports literal
page mentions and normalized phrase matches in the references separately
from prompt coverage. These diagnostics cannot detect all valid paraphrases
or determine whether the decision follows from the cited passage. The
archive, PDFs and model are local. A fresh checkout can run the
[offline controls](../../../tests/project_benchmark/README.md#separate-finding-evidence-from-using-it).

```bash
python3 -B tests/reuse/program/campaign.py source-use runs/aipostdoc_source_use_2026-12-17
```

## Decision and next test

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Limit |
| --- | --- | --- | --- | --- | --- |
| Retain researcher-directed passage lookup | The chain supplied enough text for three directions and two full explanations. | Missing classical comparison and formula limit these returns. | Selected queries, two papers and bundled calls | Reopen the relevant PDF page for absent qualifications and equations. | No autonomous retrieval or tool ranking. |
| Reject this complete answer workflow as tested | Zero complete answers against the requirement to pass all four. | The incorrect imputation claim and missing citation support veto reuse. The source and completion checks passed. | The answer format, model and evidence layout may interact. | Test how the existing model records a fact before it decides. | No rejection of the underlying retrieval tools or research direction. |

| Inference status | Finding |
| --- | --- |
| Hard veto screen | No invalid inputs, leaked task labels, wrong papers, late or incomplete generations. The invented page is an answer error. The decisive controls were intact. |
| Statistically supported ranking | None. One greedy answer per visible cell, two shared papers and one reviewer provide no independent replication. |
| Descriptive differences | The chain's two supported paraphrases and the supplied equation show some use of evidence. Timing, phrase counts and grades describe these cases only. |
| Default readiness | No change. The supplied passages were a diagnostic control. The result cannot establish survey acceptance, comprehensive coverage, or product readiness. |
| Next evidence needed | Test a narrow repair on development cases first. Any ranking would require independently authored tasks on more papers, independent scoring and predeclared uncertainty analysis accounting for shared sources. |

**Critical review.** The strongest alternative explanation is that the
model knew the distinction but the answer format encouraged terse labels.
The explanation field was implicit. This can explain missing support even
when the verdict was right. It cannot make the mandatory-imputation verdict
correct. The supplied passages also changed selection, length and layout,
so this comparison cannot isolate the cause of that reversal. Three claims
were false. A constant rejection would look good on direction alone.
The weakest evidence is the small, visible set and single reviewer.
A fresh set with complete, page-supported answers and appropriate
abstentions could overturn the reuse decision.

**Handoff.** Start with the saved RANG02 p. 6 reader passage and the
metadata-only search result. Keep the model fixed. Pair the original
imputation claim with the statement that the likelihood can omit terms for
missing observations.
Compare the present format with separate page, quotation and explanation
fields using the existing llama.cpp JSON support. Allow absent evidence
and an explicit abstention. Require opposite, justified decisions with
the passage and two abstentions naming the missing rule with metadata
alone. Reopen every cited span. If the quote and page are right but the
verdict is reversed, focus on interpretation. If even copying fails,
address citation extraction first. Treat these as regression cases.
This proposed comparison has not run.
