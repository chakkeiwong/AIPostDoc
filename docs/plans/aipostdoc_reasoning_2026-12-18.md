# Can a research assistant use checked facts to revise and defend a conclusion?

18 December 2026, Shanghai. [Master program](aipostdoc_reuse_master_2026-12-15.md) ·
[Decision](aipostdoc_reasoning_2026-12-18.json) ·
[Results](../AIpostdoc/results/aipostdoc_reasoning_2026-12-18.md) ·
[Restart](../AIpostdoc/reset_memos/aipostdoc_reasoning_2026-12-18.md)

## Objective and output before choosing a method

A researcher needs an answer that identifies the relevant subjects, states the evidence
for a conclusion, keeps the limits attached and revises the answer when new evidence
changes what follows. The [previous study](../AIpostdoc/results/aipostdoc_review_transfer_2026-12-18.md)
found 33 correct verdicts with citations in 144 first replies, but only two complete
answers. A descriptive recheck of the 92 decidable first replies found 26 incorrect
decisions among 32 exact citations. Substituting perfect verdicts and citations after
the fact, while retaining the other four choices, could complete just one answer.

Deliver a reusable, offline-replayable comparison on fresh development material,
a worked research synthesis grounded in paper passages, and a test of which parts
of setting and grading a question can be delegated. Preserve first attempts. Judge
the inference and how it changes. A working launcher, a correct citation, six
agreeing fields produced by one hard-coded lookup, or a well-formatted summary
cannot establish that an assistant understood the evidence.

## Research intent and skeptical audit before execution

The question is whether assistance with **facts before inference** fixes the review.
The proposed comparison originally lacked a direct extraction measurement. A reader
can point to the right record without applying the condition to the right object.
Giving a formatted fact list also changes length and salience. Add a separate
extraction task, report cue sensitivity and compare restoration with a fresh context,
a matched neutral context and the previous answer. A difference between the ordinary
and assisted prompts alone cannot identify a causal mechanism. Checking only a verdict
or preferring any reduction in abstentions would repeat the previous failure.

| Stage | Comparator and method | Primary test | Failure and response |
| --- | --- | --- | --- |
| I. Read and reason | A uses the original six-field first-reply format. B adds only the values, visible positions and missing flags recovered by a program. E separately extracts values and positions from the same displays without explanatory options. | On one unused subject, move the condition between two objects. Preserve the finding under rewording and order, reverse the decision under negation, qualify it correctly. Include absent and incompatible rules. Independently test incomplete coverage. | Wrong extraction calls for the existing calculator C on supported templates. Wrong use of supplied values calls for separating extraction and application of the rule. |
| II. Try repairs | Compare the same-model calls with applying the explicit rule to E's values, and with C from the display. Compare a fresh answer on restored evidence with a previous-answer reminder and a neutral control. | Match the independent decision and positions. Compare scope, rationale, qualification, action and conclusion. An unresolved case needs the specific missing check. For restoration require a correct initial request and a correct revised answer, and report revision alone. | Any wrong inference vetoes unattended use on that topic. Challenge surviving methods on another unused subject. Expose recognizer failures instead of fabricating a decision. |
| III. Synthesize | Contrast two papers on forecasting, starting with DeepAR and DeepState. Use the existing ResearchAssistant development copies. Vary which evidence is visible, test an apparent tension, and change a premise in a separately marked test report. | Both source contributions, the distinction that resolves the tension, a warranted implication and its limits must survive paraphrases. A changed premise must affect dependent conclusions and preserve unrelated ones. | Check alternate readings and source locations before generation. A missed implication calls for explicit comparison by subject and assumption, then a new attempt. Original sources are never changed. |
| IV. Construct checks | Compare program-generated variants and keys with independent calculations from visible records and anchored paper expectations. Challenge them with altered subjects, duplicated evidence, inconsistent records and unsupported wording. | Reject or leave open every invalid case, accept valid cases, and name which topic-specific judgments still required an author. Test the generated tasks on real replies. | Disagreement or key leakage invalidates the affected test. Repair and recheck before drawing conclusions. Template generation alone cannot establish open-topic grading. |

**Pass and veto rules.** A reader passes a topic only on all applicable variants,
all six fields and exact displayed evidence. Keep disagreements solely about the
next action separate. Report two-field and extraction scores separately, paired
gains and losses, and counts by evidence condition. No pooling replies or choosing
a method with the key. Test exactness of extraction independently of whether the
right inference happens to result. A deterministic rule can be correct on its
input language and still need author-supplied semantics. Cases with incompatible
equal-authority records must request reconciliation. A missing rule calls for
retrieval. Observed short coverage calls for the remaining outcomes.

A failed reader is a repair trigger, never a reason to abandon independent work.
Stop an affected comparison for a broken key, missing source, unexpected model or
token limit, leakage, corrupt run or exhausted budget. Preserve invalid attempts,
repair locally within the budget, check the smallest counterexample and rerun
under a new name. Log partial attempts. If still invalid, mark that comparison
unavailable. Costs, formatting, token counts, warnings and field breakdowns are
explanatory. An all-variant pass is bounded engineering evidence. One model and
related variants give no statistical ranking, default choice, or reliability
estimate for unseen questions. The strongest alternative is option or instruction
sensitivity. Inspect results on both directions and include cases with the same
choices and different answers. A formula or an inaccessible article is never
verified by matching a string.

## Defaults and budget

* Base d1432788. The user's twelve hours run from 18 December 20:23:35 to
  19 December 08:23:35 Shanghai time. Stop inference by 07:23:35 to leave
  one hour for verification and delivery. Allow up to ten elapsed model hours
  and 600 calls total including retries, sequentially. The last study used
  12,128 seconds for 399 calls. The caps allow about twice that time per
  call at full allocation. They are ceilings for the four comparisons,
  bounded repairs and fresh challenges, with no statistical interpretation.
  Reassess actual cost after the first small batch. Stop when the evidence,
  feasible repairs, tests, master update and handoff are complete or at the
  deadline. Do not repeat successful calls to fill time.
* Use the same local Qwen2.5-7B-Instruct Q4_K_M, llama-cpp-python 0.3.16,
  ChatML, greedy seed 0, 4096 context, 512 output tokens, 128 margin and six
  CPU threads to isolate changes from the earlier reader. Verify runtime,
  weights, prompt sizes and raw selections. GPU deliberately hidden with
  CUDA_VISIBLE_DEVICES=-1 and zero GPU layers. Keep the worker and old study
  unchanged. No installations, new weights, external inference or uploads.
* Use the existing prepared-choice baseline as a diagnostic. A grammar can
  force a plausible answer. Give each call one display, no sibling or key.
  Hold options fixed across arms, vary answer positions without consulting
  correctness, inspect round trips. Earliest checks are independent keys,
  positive and negative controls, and an omitted fact. Extra fields and
  a constrained choice cannot establish free-form writing ability.
* Use deliberately small, author-selected examples. Case counts follow the
  factorial changes below. Treat these as development exercises permanently.
  Prices, topics, codes and wording in fictional records are illustrative.
  Keep M7 protected, H7 paused, R1 open and all confirmatory material outside
  this study. No industrial model choice, construction, or final acceptance.

## Commands and evidence

From the AIPostDoc root, use Python 3 with CUDA_VISIBLE_DEVICES=-1 and the
cached worker under runs/reuse_2026_12_15/replay-clean-02/envs/local.
Use the existing campaign entry point with the reasoning command. Each model
launch under runs/aipostdoc_reasoning_2026-12-18/ gets its own directory,
immutable first answers, prompt hashes, command, revision, input and script
hashes, device settings, attempt count, time and result path. Keep compact
answers, provenance and replayable scores in docs/AIpostdoc/results/.
Verify using both mission validators, the decision checker, focused tests,
previous archive replay and the CPU suite. Record stage commands, amendments
and timing in the results. These plans supersede prior launch limits only for
the new study. Existing signed-off sources and runs remain intact.

## First design freeze

The first fictional example is a port tariff. A mapping identifies which
dock handles grain and which handles timber. An exclusive inspection rule
applies to one dock, is absent, or appears in two equally authoritative
incompatible records. Four conditions × two phrasings × two evidence orders
× two claim directions give 32 reviews per arm. Extraction sees 16 unique
displays once each, without either claim. These are paired uses of a single
extraction. Use the existing equality operation on unambiguous inputs.
The calculator must expose both values on conflict. The absence of a match
in unrestricted language must never certify absence. Validate the known
sentence forms against a second reading of the displayed text and test an
unknown form explicitly. The first batch is one full contrast over the four
conditions, both arms, fixed direction and record order. It counts towards
the schedule. Freeze later subject data and controls before their first calls.

### Preflight at 20:28 Shanghai

Both mission checks and the decision validator accepted. Branch scores are
ordinal planning judgments. The independent assignment test initially looked
for lower-case dock at the start of a sentence. Replaced it with explicit
case-insensitive checks of both cargo assignments. The port task now explicitly
requests the mapping and all notices, ruling out an alternate minimal citation
on conflict. Each record set has four entries, replacing omissions with neutral
information. Options rotate by phrasing and order, fixed across conditions,
arms and both claims. The first batch contains the four conditions in the
original affirmative order, with calls alternating A/B and B/A. The remaining
56 calls cover all other cells. E reads each of the 16 displays once. Use
`python3 -B tests/reuse/program/campaign.py reasoning STAGE --generate`
with pilot, port and extract in that order. The same command without the last
flag checks existing logs. Continue only with valid reads and within budget.

### Pilot review and runtime sensitivity

The eight calls completed and replayed. Each used under 25 seconds on this
machine, so the next two stages fit comfortably. Inspection of the model
metadata found that the inherited ChatML wrapper supplies an empty system
message. The model's embedded default supplies a Qwen identity and helpful
assistant instruction. Keep the matched A/B comparison unchanged. Include
a separate format check with the embedded system content and a short
decision-only control with and without the six-field requirement. Treat
these as controls for interface sensitivity, never as a replacement for a
failed first answer. A repeated failure on the same subject triggers a
change in how the answer is constructed. Validate extraction separately
and derive the two objective fields from certified inputs where possible.

### Revision, coverage and interpretation controls before launch

* Reuse all eight original port omissions from A. Each maps to two complete
  outcomes with unchanged wording, order, claim, mapping and letter choices.
  The restored notice replaces an irrelevant record. Keep the 16 A answers
  on those complete displays as the untouched baseline. In 16 additional calls
  prepend the original selected labels including the exact earlier decision.
  In 16 paired calls substitute a neutral archive note of identical ChatML
  token count. Both get the same instruction to use the current records.
  Mention the prior missing record and the replacement position in both.
  Present no grade. An effect of the prior text relative to a neutral note can
  still reflect content or salience. A full process pass requires correct
  handling of the omission and a complete revised answer for **both** outcomes.
* The new coverage topic concerns all registered monitoring stations meeting
  a limit. Ask both directions in two orders. Cover a complete register,
  incomplete results, missing size, and one observed exception. These 16
  displays receive the same A and B conditions. The explicit register operation
  covers positive or incomplete counts. Use an independent finite enumeration
  of possible completions and a direct witness for the observed exception.
  Test incompatible counts and unknown text. Counts are chosen to make
  exhaustive checks small. The question concerns these stations alone.
* Distinguish a correct sign by luck from correct extraction. Require every
  record label including distractors. Count decisions and citation positions
  separately on both claims after applying the rule to the observed labels.
  A malformed extraction (two assignments, no assignment, repeated identical
  notices) is a failure, never a justified abstention. For an independent
  challenge to the extraction method, present each distinct sentence alone,
  classify its role and value, then compose the resulting labels across
  displays. Report reuse of the same answer and number of calls. No ranking
  by treating repeated labels as independent samples.

### Two-paper comparison and transfer, before generation

The two articles are already in the local ResearchAssistant development
library. Use Salinas et al., arXiv:1704.04110v3, physical pages 4, 5 and
10 and Rangapuram et al. (2018), official long version, physical pages
4, 6 and 12. Both involve recurrent networks. Why can two papers both
drop a likelihood term but require different actions at the next step?
Check pages against source and equation before admitting any summary.
Restrict claims to the cited papers, independent of later library defaults.
Use author-written paraphrases anchored to physical pages. No redistribution
of PDFs. No claim about production code, relative accuracy or all kinds of
missingness. Inspect evaluation sections as well as the missing-data remarks.

Use four source conditions for the genuine comparison. Present both
descriptions, withhold either one, or withhold both. Keep two unrelated
facts about study design available. Cite every available decisive description.
The question asks whether the specified procedures for updating the network
at an interior gap are the same in the two papers. Only joint evidence can
settle the comparison. Ask both directions, rephrase both records, and
reverse display order. That yields 32 first reviews. Compare the six-field
baseline to a focused comparison with the same evidence and options that
asks for the mechanism first. Inspect every source and distinguish limits,
action-only discrepancies and wrong scientific statements. A separate
single-field route will test if a long response format is interfering.

Use a short fictional report with two procedures, adapted from the comparison.
A single equation for the first procedure changes from a lagged target input
to a covariate-only input. The common rule about a missing likelihood term,
the other procedure and absence of a performance experiment remain unchanged.
An explicit common implementation rule defines what to do when a direct
input is unavailable. Ask for an input, intervention, cross-procedure
comparison and evidence limit on an original, a paraphrase and a changed
report, in two orders. Require all fields and the expected invariances on
both triples. Include a condition with the implementation rule removed.
The edited report cannot support any assertion about the papers.

**Test construction.** Reconstruct a second review bank from a small
declaration of facts. For a fresh scope test switch the codes used by the
mapping as well as the named subject. Supply new words, codes, notices and
advice once, reuse the port operations. Verify generated expectations
by reading displayed text independently. Challenge wording outside the
recognized language and missing, conflicting or repeated facts. Count
abstentions separately from invalid inputs. A successful computation does
not establish that the system can infer the governing rule or acceptable
advice on an arbitrary topic.

### Format control and repair allocation

Test the default Qwen system text on all 32 original A prompts, holding the
ChatML wrapper fixed. Ask for a single decision on the same 32 claims under
both system texts. Keep the literal claim, the records and the equal-priority
rule. Remove advice, citation requests and choice lists together. This is a
task simplification, so it cannot identify the effect of output length alone.
Compare decisions within displays and use the full baseline for any claim
about explanations. The empty system and full format already ran, giving
three additional groups of 32 calls. Use the model file's literal default
system sentence. Verify it in metadata and check the serialized messages,
choice order and token counts. These changes do not affect the old launcher.
For a separate open decoding control retain the first unforced reply on
16 port cases (both orders and directions on the original wording).
The prompt still requests one decision. Accept only the requested decision
object. Mark other replies as formatting failures, preserve them unchanged
and do not infer a decision by searching their text.

The independent coverage test uses integer n registered, r reports,
f failures among reports, and u failures among nonreporters. Given
n >= r and 0 <= u <= n-r, universal success is f+u = 0. The opposite
is f+u > 0. The Z3 checks via MathDevMCP examine both implications on
each set of supplied integer premises. Exact counterexamples and direct
enumeration are checked separately. This encoding assumes exhaustive
binary outcomes and unique station identities. Reject impossible counts.
The blanket phrasing about signed-off sources above refers only to
preserving previous work. It implies no scientific acceptance.

### Second subject, before any observatory call

For the new topic the two programs are comet tracking and stellar photometry.
Change the instrument assignment independently of which instrument requires a
dark frame. Test both assignments with all 32 variants under A and B, a
total of 128 calls. Separately classify each distinct record once. Previously
the mapping never changed independently of the rule. A constant extractor
for the target code could appear correct. Require correct observed role,
code and position under both assignments and contrast each pair holding
the notice fixed. Give no credit for refusing a supported input. Reject
an unrecognized sentence, three assignments, or a repeated rule with the
same value. The names are fictional. The premise about a dark frame is a
stipulated local policy, independent of actual observing practice.

### Launch review at 20:43 Shanghai

The initial grid totals 476 calls. The remaining 124 are a ceiling for
technical retries and targeted repairs, including the separate scientific
decision check. Sequentially run pilot, port, extract, single, restore,
coverage, papers, papers-focused, report, system, short, short-system,
open, observatory-single and observatory. Before continuation verify the
previous model directories. Commands use the shared time and call limits.
Ten focused tests pass. Reconstructing pilot and port still yields identical
inputs. Replacing withheld paper descriptions with neutral facts from that
paper removes a record-count cue. Check the two descriptions and all
filler anchors with Poppler against pinned ResearchAssistant editions.
These checks establish the expected meaning of the passages by reading,
not by a string match. Reading is bounded to this specified comparison.

### Follow-up design, fixed before the remaining subjects are scored

The first 89 calls include all port reviews and both extraction conditions.
One missed assignment was reused on 16 displays. The first queue exited
before launching a worker. It consumed no calls. After the eight pilot,
56 port and 16 extraction rows verified again, the replacement queue
started at single. No earlier answer was discarded.

[Pan et al. (2023)](https://aclanthology.org/2023.acl-long.386/) suggest
delegating subquestions before applying an explicit operation. The
[paper and code audit](../AIpostdoc/results/aipostdoc_reasoning_2026-12-18.md#what-to-reuse-from-programfc)
rules out using the released binary fallback for missing information.
Test this decomposition with our existing worker, no external API and no
generated code. We supply the decomposition, role definitions and rules.
A model that labels a sentence has not chosen the right decomposition
independently. A correct assembled answer needs every contributing fact,
location and consequence. Score the final answer and the inputs separately.

| Additional stage | Comparison and units | Diagnostic and falsifier |
| --- | --- | --- |
| papers-short | Same 32 displayed claims as papers, decision only under the original empty system | A correct sign without its explanation is a format diagnostic. An answer without two explicit procedure descriptions must remain open. |
| port-roles, observatory-roles | Ask separately for the assignment and the exclusive requirement on each of the same nine and eleven single sentences, 40 calls | Recombine the two answers per sentence. A sentence cannot fill both roles. Any lost assignment, false notice or wrong code fails extraction. Apply equality and reversal without a key and test both changes of assignment. |
| paper-facts | Two questions on each of the ten distinct real-paper summaries, 20 calls. Ask how the missing recurrent input is handled and what happens to its likelihood term. Use the visible source name to bind the two answers. | On precisely these displays, compare the two methods only with both descriptions. Require both explicit procedures, correct likelihood handling and exact evidence positions, including on missing sources. Qualify performance independently. Test swapping inputs and changing a rule with fictional summaries to expose method-name shortcuts. |
| report-facts | Three calls on each of the eight complete fictional reports, 24 calls. Read the direct input of each recurrence and the stated policy for a missing direct input. | Compute which procedure requires a draw and whether the two actions match, including the case where the implementation rule is missing. Compare to the original first four fields. Do not supply the last two fields from the key. Report separately whether retaining the original answers for those two fields gives a complete report. |

These 116 additional calls plus 476 already planned leave eight for
a final targeted challenge or technical recovery. Count unique calls,
including failures. Repeated uses of one answer do not provide independent
evidence. Keep the original prompt format, context, model and runtime
limits for all four comparisons. Verify a simulated success, an erroneous
extraction and a corrupted archive. Reject missing or duplicate inputs.
If a comparison fails, trace which primitive changed and preserve narrower
valid uses. Never choose answers with a key. An authored explanation
assembled from correct identified facts is a separate demonstration.
The strongest alternative to successful decomposition is the small,
highly patterned vocabulary. Test the passage changes and answer
directions explicitly. A fixed role inventory is an assumption and
cannot establish transfer to an unfamiliar discipline.

### Offline test of evaluation construction and revision

The restoration control found abstention on every prior-answer and
neutral prompt. Before using a model to narrate a change, check that a
program can trace it. Author a small, independent description of a source
assignment and an exclusive policy. Use only the known equality rule.
A checker receives the explicit vocabulary, templates, claim and displayed
records. It must report why the finding is determined, missing or in
conflict, which subject is covered and which evidence would settle it.
Compare with expected facts from the design. Never pass the design state
or the advice key to the checker. Keep this bounded to the two subjects
and a demonstration with a third subject. This is a protocol check, with
no additional model calls or claims about model behavior.

For each of the 32 port and 64 observatory cases, check all 24 permutations
of four records against the corresponding permutation of citations.
Remove each visible rule in turn or add either rule to a gap. Include the
16 specific changes used in the model restoration comparison. Trace the
change from two conflicting notices to a single ruling notice, and from a
single notice to a gap. Repeating a notice, inconsistent mappings,
unknown wording, unknown claims and malformed input must fail explicitly.
Do not deduce absence from a failed parse. For a third subject use a small
declaration about which of two research cohorts a data-use restriction
covers. Freeze directions, assignments, records and expectations before
running. Reversing the order of assignment and policy records must never
change scope. Number of variants follows from permutations and variant
axes, without a probabilistic interpretation. If any disagreement occurs,
preserve the failing input and repair the checker or design locally.
No pass here establishes the sufficiency of a source or a new research
question's semantics. This test does not score prose quality.

### Last eight calls if no recovery has consumed them

Before the first paper launch, reserve a name-swap check using two
fictional procedures, Alder and Birch. Give both names the identical
two possible gap descriptions. One uses a predictive draw and the other
has no direct target input. Both omit the likelihood term. Apply the
unchanged two questions from paper-facts to all four passages in the
names stage. These eight calls use the remaining ceiling only after
all prior answers replay successfully. Test all four paired comparisons
and both claim directions by computation. Require exact primitive values
and computed scope under both assignments. Constant likelihood treatment
does not test sensitivity to a change in that term. This checks for a
fixed name or constant inequality shortcut on these descriptions only.
If a technical retry consumes the reserve, omit this entire comparison
and record the cost. Never spend past the combined ceilings.

### Station repair after the first coverage results

All four complete-register decisions failed in both arms. Check whether
the known operation and explicit counterexamples can settle each of the
16 displays independent of the reader. For positive integer register
sizes up to six, enumerate every admissible count of reports and observed
failures and every binary completion. Six is a convenience limit for a
quick regression that includes the original size four, smaller examples,
and more than one outstanding station. Check the equivalent unknown-size
cases separately. Reject impossible counts and Booleans. Compare the two
possible conclusions with the eight saved MathDevMCP checks on the original
integer premises. Output the range of failures and examples, plus which
fact to obtain next. A count summary assumes distinct reporting stations,
all in the register. The check cannot verify that real data satisfy this.

### Check the distance from a question to its premises

The paper tasks supply summaries. A perfect answer could conceal failure
to locate the underlying evidence. As an additional diagnostic, use the
existing ResearchAssistant passage ranker and the two pinned full-paper
catalogues. Both papers are already known. First check their PDF digests,
every indexed text offset and the frozen ranker. A source mismatch stops
this diagnostic. The queries below are fixed after source inspection but
before running these searches. They are authored and may favor these
papers. No answers, quotations, labels or page numbers enter ranking.

* Broad question per paper, first two distinct hits. “When a target is
  missing, what happens to the next recurrent input and the likelihood?”
* Split question, one hit per part. “How does the recurrent network use
  previous observations as inputs?” and “How are missing target values
  treated in the likelihood?” Charge both searches even if hits overlap.
* Keep the original and reverse catalogue orders separate. Compare
  opening only the linked pages with the previous study's expansion by
  one and two neighboring pages. Count each unique page once per paper,
  including overlaps. Also record whether consulting the full articles
  would supply the remaining locations. No inference or tool ranking.

Primary check for this retrieval diagnostic only. Recover the cited
update and gap treatment in **both** papers, including both likelihood
omissions. For the fuller explanation also require the absence of a
reported DeepAR gap experiment and the role of filtering in DeepState.
Define these as the six named locations (two per paper for the core,
one more per paper for the extension), using the prechecked phrases on
physical pages 4 and 10 in DeepAR and 4, 6 and 12 in DeepState. Distinguish
a hit containing text from visiting its whole page. Verify phrase
occurrence on the correct page of the correct edition. A missed location
fails this reconstruction even if a different passage might suffice.
A visit cannot establish a formula or an interpretation. Verify swapped
papers and a wrong location fail independently of the reader. Do not
change queries based on misses. If neither search recovers the premises,
check what a direct lookup of a section heading recovers and identify
the remaining required evidence. No use of the comparison key to guide
an automated search. An explicitly source-informed follow-up stays separate.

Use CUDA_VISIBLE_DEVICES=-1 and the existing Python and Poppler. Command
`python3 -B tests/project_benchmark/paper_premises.py runs/aipostdoc_reasoning_2026-12-18/lookup-01 --run`
then omit the flag for local verification. Preserve the compact page
lists, costs and reference locations without paper text and validate
their arithmetic without local PDFs. Up to three local attempts of
five minutes each for infrastructure or a predeclared follow-up, a
convenience limit for two short papers. No model calls. This work shares
the original deadline. Baseline, missing evidence, equal requested hits,
independent admissibility, explicit search costs and the restriction to
paper-specific lookups address the main risks of the comparison.

### Check the report calculation independently of formula names

The report comparison relies on the original field key. A numerical
match obtained by confusing the two methods is insufficient. Before
interpreting report replies, read the two visible recurrence arguments
and implementation condition from the supported report records alone,
withhold the answer key and validate all four variants in both orders.
A missing implementation rule leaves only the effects that depend on
it unresolved. Test changing the role of the second procedure as well,
including the case where both procedures require a draw. Reject name
changes, malformed equations, inconsistent text and duplicate definitions.
Compare the resulting dependencies to an independent truth table with
a present, absent or explicitly negative policy. Claim only coverage
of those explicit alternatives. These are deterministic engineering
checks run with the other focused tests. No alteration to model prompts,
scores, first replies or comparison criteria.

### Follow-up for the missing filtering step

On both orders, the four linked pages for the split questions supplied
the update and gap passages in each paper, plus the experimental caveat.
The pages did not include the role of observations in filtering. DeepState
p. 6 starts with the two words “filtering algorithm.” Use that visible
fragment as an additional query on DeepState. Keep the literal heading
“Likelihood computation” as the separately labeled source-informed
control. Use two hits for each (the inherited baseline), checking linked
pages and one neighbor per side. Test both orders, charge the extra
visits after the split questions, and accept retrieval of the complete
reference only when all six locations are present. The fragment is
chosen **after** reading the paper. This is a debugging comparison, not
a method for autonomously choosing a follow-up. Store the follow-up in
lookup-02 with the same command and time limit and check that lookup-01
replays unchanged. No further query editing after this test.

Use the additional `--follow` switch for lookup-02 in both modes.

### Exploratory checks after the first 225 replies

Some replies selected an unsupported performance ranking while
abstaining on a comparison. Others gave incompatible answers to
the two draw questions and their comparison. Reuse the existing
consistency_audit.reply_conflicts for claims in six-field reviews.
Require no knowledge of the answer key. The check can flag an
unsupported conclusion relative to the chosen decision or an
uncited binary verdict. No gap templates are supplied. For the
different report fields, compare stated draw requirements only.
Under the declared reporting convention, comparison with an unknown
action stays unknown. Two identical known actions imply yes. Different
known actions imply no. Do not consult the correct input, implementation
rule or result. Reject a draw claimed to be required or unresolved when
Cedar is explicitly said to have no direct target input. Validate the
implications on the complete table before applying them.

Report counts of flags, false flags on exact answers and missed errors,
separating action-only differences. A warning can indicate a need to
recheck the answer. A silent check does not certify correctness. This
is diagnostic after seeing the early responses. No change to scores
or attempts and no ranking. The independent formula and paper checks
are still necessary.

### Can a checked example replace repeated grading?

The internal consistency check missed both changes to Cedar's
equation. Apply the existing CheckList invariance and directional
tests and the contrast-set group criterion across replies. The point
is to measure how much review remains when answer keys are expensive.
This is an exploratory offline analysis of development answers,
including replies already seen. Keep grades and response selection
unchanged. No inference or new observations result from this step.

Two separate tests. First compare *pairs* of observed replies without
a correct answer. For a fixed display reverse the question and require
the opposite decision (unknown stays unknown) with all other fields
unchanged. For reversed displays remap the citation positions and
require the other fields to agree. For a specified faithful paraphrase
keep all fields fixed. A difference establishes a problem in the pair,
never which member was wrong. Check the old first exercise replies
(fresh, reserve and legacy, 144 rows). Apply the identical check to the
new port, station, observatory and paper baseline replies. On the old
four report-copy triples, also use the declared reversal. Every field
except the citation must switch in those edited examples, with a binary
decision and two choices per explanation field. A common wrong answer,
including blanket abstention, can pass an invariance check. Count
unflagged wrong pairs and any warning on two right answers by relation.

Second, can **one** checked member supply the rest of each key? Use
the first display in a preassigned group, regardless of the model answer.
Apply the same operations to its correct reference. Compare independently
with the full stored keys, including every field. Test the full result on
the real selections and compare to original errors. A discrepancy invalidates
key reuse for that group. A bad starting key can spread to every member.
Test one such mutation and show that consistency alone misses it.
For report copies, supply the two alternatives and the direction of
change once. For other exercises never infer a changed finding just
because some text changed. Break groups on any change to a relevant
fact or scope. The predeclared groups use the wordings and orders of the
designed exercises. Report the number of trusted answers and relationship
declarations needed, not an estimate of hours saved. These data cannot
measure whether the system can choose a correct starting answer, identify
a paraphrase or construct a consequential change unaided.

Use the existing offline replays and the original M17 PDF, unchanged.
Check public displays and variant membership, matching order and choices,
and reject a missing or repeated variant. The prior and current source
and output hashes still apply. Use Python and Poppler with the GPU hidden.
Run the focused pytest tests, then
`python3 -B tests/reuse/program/campaign.py replay-reasoning --relations`
on the completed archive. Save the result as relations.json alongside
the compact replies. During development score verified completed stages
only and keep partial summaries local under checks-02. These short
deterministic checks have the original time boundary. They change no
scientific acceptance criterion or default.
