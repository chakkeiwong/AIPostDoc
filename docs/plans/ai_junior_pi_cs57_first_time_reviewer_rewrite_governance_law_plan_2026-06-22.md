# CS57 First-Time Reviewer Rewrite And Governance-Law Test Plan

Date: 2026-06-22

## Objective

Record the first-time-reviewer lesson as a reusable proposal-writing law and test it immediately by
rewriting the current AI Junior PI proposal away from private project memory and toward a reader who is
smart, senior, fair, skeptical, and new to the project.

The goal is not to shorten for its own sake. The goal is to remove the archive from the reader's lap.

## Trigger

The PI read the CS56-expanded proposal as a first-time reviewer and found many parts impossible to
understand: specific artifacts, specific internal experiment names, governance/process language, and
private details that even the PI could not reliably decode. This is not a cosmetic problem. It means the
proposal is still being written from the project archive outward rather than from the reader's ignorance
inward.

## First-Time Reviewer Law

```text
The reader knows the field, not our history.

The main proposal must not require knowledge of internal plan IDs, artifact names, file paths,
fixture codes, reset memos, governance labels, or prior experimental shorthand. Every project-private
detail must either be translated into ordinary human meaning, moved behind a reader question, or cut.

The proposal is not a record of what we did. It is a guided change in the reader's belief.
```

## Skeptical Plan Audit Before Execution

| risk | failure mode | control |
| --- | --- | --- |
| Cosmetic cleanup only | Remove labels but leave the same private logic. | Rewrite contaminated sections in ordinary first-time-reviewer language, not just search/replace. |
| Lost substance | Cut technical details so the proposal becomes vague again. | Preserve concrete mechanism: protected action, state, first build, benchmark, and existing-tool comparison, but explain before naming details. |
| Evidence erasure | Remove paths/fixture names and make claims unsupported. | Move evidence into reader-question drawers and describe proof type in prose. |
| More sidecar work | Write a law memo but leave proposal unchanged. | Same-artifact proposal patch is required. |
| Overcorrect into marketing | Make it smooth but not buildable. | Keep first build path and benchmark families, but use human-readable names before code/file specifics. |
| False finality | Treat rewrite as final proposal status. | Preserve non-claims: no final proposal, funding readiness, benchmark win, product capability, or implementation readiness. |

Audit result:

```text
SKEPTICAL_AUDIT_PASS_WITH_CONTROLS
```

CS57 may proceed because it has an explicit same-artifact repair target and a residue scan.

## Evidence Contract

Question:

```text
Can the current proposal be made understandable to a first-time senior reviewer by removing private
project residue from the main persuasive path while preserving the concrete product, build, and
benchmark substance?
```

Primary pass criterion:

```text
The first-time-reviewer law is recorded, the master program is patched, and the canonical proposal body
is repaired so the most contaminated sections no longer require internal artifact knowledge to follow.
```

Veto diagnostics:

- The rewrite leaves unexplained file paths, fixture codes, stage IDs, or private artifact names in the
  main persuasive path.
- The proposal becomes vague and loses first-build/benchmark specificity.
- The repair lives only in a review memo, not in the proposal.
- The proposal claims final readiness after local rewrite only.

Explanatory diagnostics:

- counts of remaining private-residue markers;
- PDF page count;
- LaTeX log cleanliness;
- rendered text spot checks.

Non-conclusions:

```text
No final proposal status, funding readiness, benchmark win, product capability, implementation
readiness, external review success, BGS correctness, or unsupervised-autonomy claim.
```

## Rewrite Rules

1. No private noun in the main proposal unless it is first translated into ordinary human meaning.
2. No file path in the main proposal except in a clearly marked evidence drawer or supplement pointer.
3. No fixture code as the first name of a test. Use human names first; codes may appear only in
   parentheses or evidence drawers.
4. No "artifact exists" claim unless the reader question it answers is stated first.
5. Every mechanism section must begin with a human scene, then explain the product behavior, then name
   implementation details.
6. Evidence drawers are reader rewards, not defensive storage.
7. A detail that does not help the reviewer understand, believe, feel curiosity, or make a decision is
   moved out of the main path.

## Execution Phases

### Phase 1: Residue Audit

Scan the rendered text for:

```text
CS IDs, HBP/PR/BP/RS/PF/RR/SI codes, file paths, JSON/Markdown/TeX/PDF filenames, run commands,
proof-ladder shorthand, governance labels, artifact-heavy sentences
```

Classify each cluster:

```text
translate_in_place
move_to_evidence_drawer
keep_because_build_spec
cut_or_defer
```

### Phase 2: Law Memo

Write a durable local law memo:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/first_time_reviewer_law_2026_06_22.md
```

It should be short, memorable, and operational enough to be reused in later proposal-writing plans.

### Phase 3: Same-Artifact Rewrite

Patch the canonical TeX/includes. First target:

- opening/front-door language if it still reads like a work log;
- benchmark and proof-ladder sections that expose codes and paths before reader meaning;
- evidence-drawer sections that mention paths/file lists before reader questions;
- any visible "governance" or "artifact" language that can be translated to product or evidence language.

### Phase 4: Rebuild And Scan

Run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
rg private-residue marker scan
rg log marker scan
pdfinfo ai_junior_pi_full_proposal_v0.pdf
```

### Phase 5: Close

Write:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs57_first_time_reviewer_rewrite_close_record_2026_06_22.md
```

Close with a next frontier. If residue remains extensive, recommend a larger CS58 first-time-reviewer
rewrite rather than pretending the local pass fixed the proposal.
