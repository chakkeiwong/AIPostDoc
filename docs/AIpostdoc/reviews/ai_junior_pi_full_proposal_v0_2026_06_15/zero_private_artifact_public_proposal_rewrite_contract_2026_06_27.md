# Zero-Private-Artifact Public Proposal Rewrite Contract

Date: 2026-06-27
Status: public-proposal rewrite contract, not proposal acceptance

## Core Rule

The public proposal must be understandable to a reader who knows neither the BGS reconstruction lane
nor the proposal-writing lane.

Therefore the reader-facing proposal must not mention:

- filenames;
- file paths;
- internal artifact names;
- internal plan rows;
- local package names;
- failure-card IDs;
- case-study execution labels;
- evidence-drawer machinery;
- BGS line labels as labels;
- proposal version archaeology;
- local review packet names;
- JSON/Markdown/TeX implementation residue unless the section is explicitly a build specification and
  the object is explained as a product interface.

There is no footnote or appendix exception for private project bookkeeping. If the reader has to learn
our local archive to understand the proposal, the proposal has failed.

## Translation Rule

Every private reference must be translated into this public pattern:

1. Human situation.
2. Ordinary failure.
3. Why the failure hurts the senior researcher or reviewer.
4. Why a strong direct agent, prompt, skill file, or reset memo can still fail.
5. Product mechanism in ordinary language.
6. Small blocked-action example.
7. Reader-visible success condition.

## Examples

Bad public sentence:

```text
The BGS line-64 witness package preserved L64-A/B/C and blocked singleton model-file entry.
```

Reader-facing replacement:

```text
In one damaged-paper reconstruction, the paper and code pointed to opposite readings of a banking
equation. Choosing one would change the economic mechanism. A direct agent could describe the
conflict and still later behave as if the executable code had settled it. AI Junior PI must instead
keep both readings live and block any request to write a single corrected model until a human decision
or new source evidence resolves the conflict.
```

Bad public sentence:

```text
The CS56 target-reader review blocked v0 because the artifact pack and evidence drawer were opaque.
```

Reader-facing replacement:

```text
A proposal draft became longer, more organized, and more careful, but a first-time senior reviewer
still could not say what was being built. The draft was showing the author's workspace instead of
the product. AI Junior PI must treat that as a release blocker: the proposal cannot be sent for review
until the same document says what the product is, who uses it, what the first build does, and why this
is not just a prompt or a folder of text records.
```

Bad public sentence:

```text
See the evidence drawer for PR-01, BP-01, HBP-02, and the side-effect manifests.
```

Reader-facing replacement:

```text
The first prototype should prove one simple thing: when the draft is not ready, the review packet is
not created; when the paper conflict is unresolved, the model file is not created. The reader can judge
the product by whether the wrong next action has become unavailable.
```

## Rewrite Targets

The next public-proposal rewrite should:

- remove private archive language from the executive summary;
- replace "evidence drawer" framing with "proof the reader can understand";
- replace BGS labels with ordinary damaged-paper scenes;
- replace proposal-lane labels with ordinary reviewer scenes;
- remove visible file lists from narrative chapters;
- keep build details only where they are product interfaces, commands, or tests a builder can visualize;
- ensure every section can be read without repo history.

## Acceptance Check

A fresh reader should be able to answer, without seeing any internal filenames or artifact labels:

- What is AI Junior PI?
- Who uses it?
- What recurring pain does it remove?
- What is the first concrete product behavior?
- Why is this not just a prompt, skill file, reset memo, or document archive?
- What failure corpus motivated it?
- How does the product prevent those failures?
- What would count as a fair first test?

If the answer depends on private project archaeology, the rewrite fails.

## Non-Claims

This contract does not make the proposal ready. It defines the next rewrite standard.
