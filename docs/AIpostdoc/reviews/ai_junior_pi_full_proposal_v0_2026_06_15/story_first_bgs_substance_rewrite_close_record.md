# Story-First BGS Substance Rewrite Close Record

Date: 2026-06-16

Master row:

```text
0.859BW. AI Junior PI story-first BGS substance rewrite
```

Plan:

```text
docs/plans/ai_junior_pi_story_first_bgs_substance_rewrite_2026-06-16.md
```

Primary artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Compiled PDF:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## Verdict

```text
CLOSED_PASS_AI_JUNIOR_PI_STORY_FIRST_BGS_SUBSTANCE_REWRITE_WITH_LIMITS
```

## What Changed

The same proposal artifact was patched in place.

The executive summary's Capability 1 paragraph now identifies the BGS founding benchmark as
Boehl, Goy, and Strobel's *A Structural Investigation of Quantitative Easing*, not merely as an
internal BGS lane.

The Capability 1 opening now gives a professional story:

- a senior researcher asks for a branch-preserving candidate implementation proposal;
- a direct agent initially looks useful;
- the danger begins when code, parser checks, residual checks, and caveats become stronger than
  their evidence allows;
- the BGS case is introduced as a serious macro-finance DSGE/QE/ZLB reconstruction problem;
- the substantive economic difficulty is explained in human-readable language;
- the honest endpoint is presented as a finite family of plausible candidate implementations, one
  current front-runner, retained alternatives, and remaining source ambiguities.

A new subsection, `Why The BGS Case Is Substantive`, explains:

- sources do not all answer the same question;
- contested choices can change the economics;
- diagnostics do not answer questions they were not designed to answer;
- the honest endpoint may be a finite family rather than a singleton model.

After Claude review, the early persuasive layer was repaired again to reduce internal
artifact-archaeology language.

## Checks Run

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

Result:

```text
PASS; PDF compiled successfully; 50 pages; 312757 bytes.
```

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Result:

```text
PASS; text extraction completed.
```

```text
pdfinfo ai_junior_pi_full_proposal_v0.pdf
```

Result:

```text
PASS; Pages: 50; file size: 312757 bytes.
```

```text
rg -n "Structural Investigation|Boehl|Goy|Strobel|financial constraints|productive capacity|substantive|sources do not all answer the same question|contested choices change the economics|diagnostics do not answer|current front-runner|remaining source ambiguities|scientific status|code is evidence|finite family|witness-authority|guard ledger|branch-family manager" ai_junior_pi_full_proposal_v0.txt
```

Result:

```text
PASS; focused phrases found in rendered text.
```

```text
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
```

Result:

```text
PASS; no matches.
```

## Review Record

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/story_first_bgs_substance_rewrite_review.md
```

Review verdict:

```text
PASS_WITH_LIMITS_AFTER_SAME_ARTIFACT_REPAIR
```

## Next Frontier

Recommended next frontier:

```text
TARGET_READER_READ_OF_50_PAGE_AI_JUNIOR_PI_PROPOSAL
```

If the BGS front-door now works but the rest of the document still feels vague or dry, the next
same-artifact repair should be:

```text
AI_JUNIOR_PI_CAPABILITY_2_STORY_FIRST_SUBSTANCE_REWRITE
```

or, if the reader accepts the full spine:

```text
AI_JUNIOR_PI_FULL_DOSSIER_LAYER5_READER_REWARD_APPENDICES_AND_EXECUTABLE_FIXTURE_PACKAGE_PLAN
```

## Non-Claims

No BGS correctness, final model recovery, singleton branch truth, product capability,
implementation readiness, executable fixture existence, funding readiness, proposal acceptance,
thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised
autonomy is claimed.
