# Target-Reader Review: Prior Art And Existing Tools Chapter

Date: 2026-06-18

Plan:

```text
docs/plans/ai_postdoc_target_reader_review_prior_art_tools_chapter_2026-06-18.md
```

Reviewed artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

## Verdict

```text
REPAIR_REQUIRED_BEFORE_CLOSE
```

Section 14 is now substantively much stronger than the earlier tool-name patch. It answers the
proposal-killing question more directly, treats existing tools respectfully, and the named-tool
protected-transition example is the best new proof point. However, the second half of the chapter
still risks reader fatigue. The `Prototype Selection Ledger` renders like a procurement table and
can revive the user's earlier objection: the proposal should persuade a human, not display a
control ledger.

## Persona Reads

### Senior academic-industrial reviewer

The opening is strong. It names the objection the reviewer already has and lowers the reader's
guard by saying the objection is legitimate. The canonical contribution sentence is clear.

Failure risk: after the named transition, the chapter repeats the control-layer sentence many
times. The reviewer may begin to think: "I accept the point; now stop circling and tell me the
build consequence."

Required repair: compress the table-like selection ledger into a narrative shortlist.

### Builder/implementer

The protected-transition example is useful because it shows state, forbidden action, absent file,
restart, and PI packet. The builder can visualize the first controller boundary.

Failure risk: the prototype table is less useful than the prose before and after it. It says
`Research role`, `First candidate`, and `Replacement trigger`, but it does not feel like a build
decision a first-year PhD student or engineer can act on.

Required repair: replace the table with "first adapter decisions" in prose: what the first
adapter does, why it is first, and what would replace it.

### Vaporware-tired panelist

The named example helps. The sentence "AI Junior PI made the wrong next action unreachable" is a
real product distinction.

Failure risk: "Standing Landscape Gate" sounds like governance again. The actual content is good,
but the heading and bullet format can trigger the old negative emotion: another gate, another
ledger, another way to produce paperwork.

Required repair: rename and humanize the section as an honesty/update mechanism, not a gate.

### Human readability reviewer

The opening and protected-transition scene have reader pull. The tool-family paragraphs are
acceptable because each paragraph says what the tool does and what AI Junior PI adds.

Failure risk: the rendered table interrupts the story. It forces the reader into a spreadsheet
mode at exactly the moment the proposal should be converting prior art into a build path.

Required repair: remove the table from the main narrative.

### Skeptical friendly colleague

The chapter now answers "why not just use X?" and "why not just use a skill file?" better than the
previous version. It should remain in the proposal.

Failure risk: the chapter still needs one sentence saying the tool list is a living adapter
shortlist, not a monument. The proposal should sound eager to adopt better tools, not loyal to
names.

Required repair: make the replacement rule warmer and more explicit near the build consequence.

## Same-Artifact Repair Plan

1. Replace `Prototype Selection Ledger` table with a prose subsection:

```text
The First Prototype Shortlist
```

2. For each role, state:

- what we will use first;
- why that role matters in the first proof slice;
- what would cause replacement.

3. Rename `Standing Landscape Gate` to:

```text
How The Product Stays Humble As The Field Moves
```

4. Recast the bullets as a short narrative rather than a governance checklist.

5. Rebuild and rerun focused checks.

## Non-Claims

This review does not certify proposal acceptance, funding readiness, product capability,
implementation readiness, benchmark execution, AI PostDoc win over existing tools, final
dependency selection, license/security review, BGS correctness, thesis progress, runtime/model-file
authorization, `.mod`/YAML authorization, or unsupervised autonomy.
