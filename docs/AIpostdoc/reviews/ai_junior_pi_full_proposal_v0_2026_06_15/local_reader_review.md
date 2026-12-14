# AI Junior PI Full Proposal v0 Local Reader Review

Date: 2026-06-15

Artifact reviewed:

```text
rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
rendered_artifact/ai_junior_pi_full_proposal_v0.tex
rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

## Verdict

```text
LOCAL_PASS_WITH_LIMITS_FOR_FULL_PROPOSAL_V0
```

This is now a beginning-to-end proposal v0, not just a prospectus or an internal artifact packet.
It states a clear product thesis: AI Junior PI is meant to extend the safe senior-PI supervision
interval for bounded junior-PI research work. The proposal identifies two flagship capabilities:
bad-paper reading/research reconstruction and proposal/paper development. It also includes a build
plan, evaluation program, roadmap, adoption path, evidence drawers, and proof boundaries.

## Human-Reader Check

The draft passes the first common-sense reader check with limits. The opening explains why the
project matters before asking the reader to care about mechanisms. The document does not lead with
filenames, row IDs, or process residue. The strongest reader-facing phrase remains the ten-minute
door knock: the senior PI has to intervene every ten or fifteen minutes because today's agents are
useful but do not yet preserve the research-control state.

The main improvement in this pass is that the two flagship capabilities now contain concrete
first-prototype walkthroughs:

- bad-paper reconstruction moves from a paper packet and no-run instruction to branch-preserving
  gate verdicts;
- proposal development moves from reader failure to same-document repair and blocked review
  readiness;
- the build plan now explains why the project is not a weekend CLI wrapper around Codex or Claude.

Update after successor row `0.859BT`: the same artifact now also includes Layer 3 construction
sections and a first integrated fixture suite. The current PDF is 39 pages and includes concrete
bad-paper and proposal-development fixture specifications, first build sequences, and five
integrated fixtures.

Update after successor row `0.859BU`: the same artifact now also includes Layer 4 architecture,
design alternatives, work-block flow, adoption/trust path, and evidence-drawer design. The current
PDF is 46 pages.

These additions make the proposal easier to inspect as a product design rather than a philosophy of
research assistance.

## Skeptical Review

The proposal answers the core skeptical questions better than the previous Workbench-only framing:

- What is being built? A repository-local research autonomy controller around model workers.
- Who uses it? A senior PI or research lead who already uses AI agents but must intervene too often.
- Why is it not just a prompt or skill file? The state changes which next actions are allowed.
- Why is it proposal-worthy? The work requires typed state, protected transitions, held-out negative
  controls, baseline comparisons, and human decision-usefulness tests across real research tasks.
- What are the first two serious capabilities? Bad-paper reconstruction and proposal/paper
  development.
- What is the first measurable product outcome? Extending bounded safe work blocks from roughly
  ten to fifteen minutes toward one to two hours.

## Remaining Limits

This is still a v0. It is not yet the 100-150 page full dossier the user ultimately has in mind.
After the 0.859BU patch, the next stronger version should wait for a human target-reader read
before adding Layer 5 appendices or executable fixture package plans. Remaining future work
includes:

- executable or file-level fixture packages for the bad-paper reconstruction lane;
- executable or file-level fixture packages for proposal/paper development;
- a first implementation module map detailed enough for a student to begin coding without guessing;
- a target-reader read by the user or another human with authority to reject the proposal's emotional
  and product clarity;
- optional read-only Claude review only if external-disclosure approval is appropriate.

## Non-Claims

This review does not claim product capability, implementation readiness, funding readiness,
proposal acceptance, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised autonomy.
