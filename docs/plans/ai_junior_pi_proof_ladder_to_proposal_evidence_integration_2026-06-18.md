# AI Junior PI Proof Ladder To Proposal Evidence Integration

Date: 2026-06-18

Master-program row: `0.859CS9`

## Objective

Patch the live AI Junior PI proposal so PR-01, BP-01, HBP-01, and HBP-02 appear as a
human-readable executed proof ladder, not as another artifact list. The reader should understand
what the product now demonstrably enforces, why this is more than a prompt/skill/text-file record,
and what remains unproven.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Risks:

- The section could become a ledger of filenames, which would recreate the reader-fatigue problem.
- The proposal could overclaim from construction/held-out-style proof slices to product capability,
  benchmark completion, generalization, funding readiness, or proposal acceptance.
- The HBP-02 Claude review was not obtained; the proposal must not imply external acceptance.
- The proof ladder could distract from the six-month program if written as a completed product.
- The section could sound defensive rather than persuasive.

Repairs:

- Write as a short narrative ladder: wrong action, controller behavior, physical side effect, earned
  limit.
- Emphasize side-effect proof and restart/branch state, not file names.
- State HBP-02's Claude-review limit honestly.
- Keep the claim bounded: mechanism proof and proposal evidence, not product capability.
- Integrate into existing benchmark/evidence-drawer sections rather than adding an appendix blob.

## Evidence Contract

Question:

```text
Can the proposal now show, in human-readable language, that the Workbench has an executed proof
ladder for protected research actions rather than only a design claim?
```

Primary pass criterion:

```text
The proposal TeX is patched with a clear executed-proof-ladder section covering PR-01, BP-01,
HBP-01, and HBP-02; the section explains the side-effect/control-plane distinction from prompts and
skills; the evidence drawers point to the ladder as a reader reward; the proposal builds to PDF; and
the close record states honest limits.
```

Veto diagnostics:

- More than a small number of raw paths or filenames appear in the reader-facing proof-ladder prose.
- The prose claims blinded held-out evidence, product capability, benchmark completion,
  implementation readiness, funding readiness, proposal acceptance, AI Junior PI win over baselines,
  BGS correctness, thesis progress, or unsupervised autonomy.
- HBP-02 is described as Claude-accepted.
- The PDF build fails or introduces obvious LaTeX warnings/fatal errors.
- The proposal section is emotionally inert: a skeptical senior reviewer cannot see why the proof
  matters.

## Planned Edits

Primary artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Planned insertions:

1. Add `The Executed Proof Ladder So Far` after the baseline-calibration discussion.
2. Update `The Actual Seed Benchmark Cards` so HBP-01 and HBP-02 are visible as held-out-style
   proof slices rather than hidden in close records.
3. Update the evidence-drawer walkthrough so the drawer promises PR-01/BP-01/HBP-01/HBP-02 as a
   ladder of increasingly realistic protected transitions.

## Verification

Commands:

```text
latexmk -pdf ai_junior_pi_full_proposal_v0.tex
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py -q
```

Optional checks:

```text
rg -n "overfull|underfull|warning|fatal|error" ai_junior_pi_full_proposal_v0.log
```

## Non-Claims

No blinded held-out benchmark, benchmark completion, product capability, implementation readiness,
funding readiness, proposal acceptance, AI Junior PI win over baselines, BGS correctness, thesis
progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy is
claimed.
