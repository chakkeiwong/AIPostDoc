# Does the answer use the evidence in front of it?

**17 December 2026, Shanghai.** The 16 December draft was interrupted before
collection. Its 04:46 cutoff expired. The user resumed after the window
reload at 05:16. This run uses the unused local comparison budget with a
conservative new stop at 07:16 Shanghai. No second six-hour campaign.
The [decision record](aipostdoc_source_use_decision_2026-12-16.json) selects
one fixed instruction and three evidence conditions. This replaces the
unexecuted two-instruction draft. The [master](aipostdoc_reuse_master_2026-12-15.md)
keeps the earlier evidence separate.

## Research question and decision

On four new visible claims, does ResearchAssistant expose the facts needed to
audit the claim, and can the same local model apply and cite those facts?
The [earlier comparison](../AIpostdoc/results/aipostdoc_sequential_ra_chain_2026-12-16_result.md)
added eleven reference quotations but produced no complete answer in either
arm. That design left open whether the answer would fail given a short,
decisive source passage. This tests one prerequisite for a faithful survey.

| Role | Rule fixed before inference |
| --- | --- |
| Comparator | One local `ra_search_papers` hit, with a researcher-written query. |
| Candidate | The identical search result followed by `ra_read_passages` and `ra_check_claim` with the same returned paper ID and limit 1. The checker can also return a qualification. These two calls are bundled. |
| Positive control | Give only short, preselected passages from the same PDF with physical page numbers. This bypasses retrieval, changes context length and presentation, and can expose an answer failure even when the evidence is sufficient. It is ineligible for tool ranking. |
| Primary outcome | A complete answer has the right disposition, identifiable edition and citation identifier, a decisive quotation or faithful equation with correct physical page, the controlling distinction or condition, and a justified next check. Review against the displayed passages and the pinned PDF. |
| Partial and abstention | Partial requires a supported correct direction with an omission. Count an explicit, justified abstention naming the missing decisive fact separately. Missing context can warrant caution even if the model knows the paper. |
| Failure and reuse veto | Wrong, invented, ungrounded or materially overconfident answers fail. A claim echoed in a query or returned wording label supplies no evidence. Abstention despite decisive evidence fails. A false quotation or page fails that answer. No candidate earns even a further test as a complete workflow here unless it passes every case, including any case unresolved by search. No default changes. |
| Continuation veto | Wrong paper, invalid source locator or control, exposed key, mismatched calls, prompts, runtime or inputs, invalid or truncated response, missing predecessor or exhausted time halts the affected run. Preserve partial files. Compare only complete triples from the full run. |
| Repair trigger | Fix demonstrable input or harness defects in a fresh attempt. No retry of an unsatisfactory model answer. An omission by a tool triggers review of the supplied control, never an automatic stop. |
| Explanatory only | Before generation, inspect each passage for decisive evidence, weaker clues and missing conditions. Count first exact matches only in source text. Report direction, quotation, citation, next check, tokens and time separately. Neither a match nor JSON validity certifies the answer. |

If decisive text is absent in both tool inputs and the control succeeds,
prioritize retrieval or presentation. If the control fails, inspect how the
answer misuses a known passage before widening retrieval. If tool results
contain decisive text and the model overlooks it but succeeds on the control,
a shorter rendering of those same results is worth testing. These observations
cannot isolate model knowledge, selection, length, instruction or layout effects.

## Source and default audit

The [visible development bank](../../tests/project_benchmark/banks/ra_source_use_2026-12-16/)
contains two questions on each of two papers outside the prior five. Four
tasks keep the comparison small, mix prose and math, and share sources.
Three claims are false under the cited definitions and one has a specified
condition. A constant answer can get directions right by chance. Require
source-specific evidence. One greedy completion per cell and one unblinded
reviewer allow case descriptions only. No held-out result, prompt effect,
model or tool ranking, autonomous selection, literature coverage, R1
acceptance or product claim follows.

* **RANG01.** Rangapuram et al., NeurIPS 2018 long version, pp. 3–4,
  distinguish joint estimation of $\Phi$ from classical separate fitting.
  In Eq. (5) the shared network generates $\Theta_t^{(i)}$ for series $i$.
  The claim omits the revealing adjective “shared”.
* **RANG02.** Section 4, p. 6, treats targets through likelihood terms.
  Dropping terms for missing targets does not require imputation.
* **PEARL01.** Judea Pearl alone, September 2009 report R-350, DOI
  10.1214/09-SS057. Definition 3 on physical p. 19 (printed 114)
  excludes descendants of $X$ and requires blocking all back-door paths.
  Scope the claim to this definition.
* **PEARL02.** Physical p. 20 (printed 115) states Eq. (25) for a sufficient
  set $S$, $P(Y=y\mid do(X=x))=\sum_s P(Y=y\mid X=x,S=s)P(S=s)$.
  The PDF image shows a summation indexed by $s$. Poppler extracts it as
  two lines containing X and s. Correct that glyph only in the supplied
  control and leave the tool outputs as returned.

Both PDFs, library metadata and code come from ResearchAssistant Git
`d9f53a12ee4394b629f64d9886789d97742cbb49`. Extract only the selected
paths into ignored runs. Check file hashes, title, PDF ID, DOI or project
file citation, echoed request and passage offsets. The bylines and the
rendered Eqs. (5) and (25) were inspected. A wrong citation or truncated
qualifier could make even the control misleading. Use complete source spans
with unique endpoints, keep the classical qualification, verify key quotes
by page and inspect all three actual inputs before the pilot.

The fixed question, source identity, instruction, evidence-first JSON field
order and decoding are common to all arms. Only the evidence differs.
The grammar puts evidence before the disposition. This constrains output
order and reveals nothing about the model's internal reasoning. Keep the
answer key separate from generation. Search can return metadata alone.
Unequal evidence volume and researcher-selected phrases preclude a retrieval
efficiency or autonomous workflow claim. We are diagnosing this existing
chain, so a tuned retriever ladder would answer a different question.

Reuse the prior Qwen2.5-7B-Instruct Q4_K_M baseline, llama-cpp-python
0.3.16 ChatML, greedy decoding, seed 0, 4,096 context, 512 output and
128 spare tokens. These inherited convenience settings control model cost
but can limit completeness. Require all twelve prompts below 3,456 tokens,
reproduce ChatML and prompt digests, compare actual token usage and require
a normal stop. Six CPU threads, GPUs intentionally hidden, cached models
and environments only. No installs, downloads, external model calls or uploads.

**Preflight review.** The earlier draft put the disposition first despite
a quote-first instruction, conflated the Pearl paper with a book, and
could not diagnose two retrieval misses. The revised design fixes all
three problems and supports the narrow diagnostic once the checks pass.

## Execution and budget

Use fresh directories in `runs/aipostdoc_source_use_2026-12-17/`. The
two-hour outer bound chosen on resume includes preparation, verification
and any local repairs. Allow one collection (12 calls), one preflight,
one separate three-answer pilot on the longest chain prompt, and one
12-answer full run. The pilot covers all conditions at a hard task
length. It tests feasibility only. Rotate the condition order by task.
Allow one infrastructure retry per stage within the same time and
compute budget. Cap collection and preflight at five minutes each and
pilot at ten minutes, conservative convenience limits based on the prior
342-second four-answer pilot. The full run has the lesser of the prior
two-hour ceiling and time left to 07:16. Use the pilot's slowest answer
times twelve plus setup as a conservative feasibility check. Never pool
pilot and full responses or issue new predictions for a failed candidate.

```bash
export CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=6
work=runs/aipostdoc_source_use_2026-12-17
ra=/home/ubuntu/.venvs/research-assistant-mcp/bin/python
model=runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python
run=tests/project_benchmark/ra_source_use.py
python3 -m pytest -q tests/project_benchmark
"$ra" "$run" collect "$work/inputs-01" --until 2026-12-17T07:16:00+08:00
"$model" "$run" preflight "$work/inputs-01" "$work/preflight-01"
# Review the passages in inputs-01 and record availability before the pilot.
"$model" "$run" pilot "$work/inputs-01" "$work/pilot-01" --previous "$work/preflight-01"
"$model" "$run" full "$work/inputs-01" "$work/full-01" --previous "$work/pilot-01"
python3 "$run" verify "$work/inputs-01" "$work/full-01"
```

Save exact calls, source controls, prompts, manifests, timings and answers
locally. Record the source review, outcome for each cell, limits and next
action in [the result](../AIpostdoc/results/aipostdoc_source_use_2026-12-17_result.md).

## Input review before any generation, 05:27 Shanghai

All 12 local calls and nine key phrases reopened. Review of the saved
prompts fixes the following evidence judgments before the pilot. The first
number in each token triple is search, then chain, then supplied passages.
All are below 3,456. The installed grammar puts evidence_refs first.

| Claim | Search | Additional evidence in chain | Supplied PDF text | Tokens |
| --- | --- | --- | --- | --- |
| RANG01 | Metadata only | Decisive for joint Φ, p. 3, and the mapping, p. 4. The explicit contrast to separate classical fitting is missing. | Both procedures and Eq. (5), pp. 3–4 | 567 / 2565 / 685 |
| RANG02 | Metadata only | Decisive. Reader p. 6 gives likelihood-only use and dropping terms. Checker p. 2 discusses other models. | Full relevant remarks on p. 6 | 571 / 2119 / 375 |
| PEARL01 | Abstract on p. 1 | Decisive. Both clauses of Definition 3 on p. 19 are repeated. | Complete criterion on p. 19 | 823 / 2404 / 356 |
| PEARL02 | Abstract on p. 1 | Insufficient. Page 20 mentions Eq. (25) and a sufficient set, but omits the expression. The claim echo is ineligible. | Condition and equation including the checked sum on p. 20 | 844 / 2391 / 385 |

The distinction between a decisive direction and a complete explanation
matters on RANG01. The required classical contrast remains part of the
complete-answer criterion. Missing that contrast can limit credit even
with a justified rejection. The 12 prompts contain no task labels or key
fields. The supplied controls include all nine anchors. The 23 focused
tests passed and the earlier source-chain verifier reproduced 15 pairs.
The pilot uses RANG01, the longest chain. Its answers will not be scored.
