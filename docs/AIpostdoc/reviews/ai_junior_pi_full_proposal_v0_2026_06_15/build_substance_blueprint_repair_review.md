# AI Junior PI Build-Substance Blueprint Repair Review

Date: 2026-06-16

Artifact reviewed:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Plan:

```text
docs/plans/ai_junior_pi_build_substance_blueprint_repair_2026-06-16.md
```

## Review Question

Does the repaired build layer answer the actual-reader criticism that the proposal sounded
hand-wavy, skeletal, slogan-like, and too close to vaporware?

## Local Verdict

```text
PASS_WITH_LIMITS_FOR_BUILD_CONFIDENCE_REPAIR
```

The repair now gives a skeptical builder a concrete mental model of the MVP:

- module ownership and authority boundaries;
- canonical month-one PR-01 command path;
- protected wrapper behavior;
- created files and deliberately absent `review_packet.md`;
- records the gate reads;
- validator pseudocode;
- pytest-style first tests;
- week-by-week rough-prototype burden;
- same-model baseline comparison;
- explicit explanation of why this is not a weekend CLI.

This is not product implementation, product capability, implementation readiness, funding
readiness, or proposal acceptance. It is a proposal build-substance repair.

## Claude Review

Claude probe succeeded with `OK`.

The first broad Claude review prompt hung and returned no useful output. A compact read-only
Claude review then returned:

```text
PASS_WITH_LIMITS
```

Claude's substantive objections were:

- first command story was slightly inconsistent between `gate-action`, `write-packet`, and
  `prepare-review-packet`;
- the build layer needed one compact month-one demo snapshot;
- the month allocation was credible but could better expose integration risk.

Same-artifact repairs applied:

- made `prepare-review-packet` the canonical first protected demo;
- explained `gate-action` as an inspection/debug command;
- added `Month-One Demo Snapshot`;
- listed created files and deliberately absent `runs/pr01/review_packet.md`;
- aligned Work Package 0 language with the canonical demo.

## Checks

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n '^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!' ai_junior_pi_full_proposal_v0.log
rg -n 'Month-One Demo Snapshot|The First Commands|The First Protected Command Path|review_packet.md|File deliberately absent|wrong file is not written|What Each Module Must Own|What The Model Is Not Trusted To Decide|Where The Months Actually Go|Why This Is Not A Weekend CLI' ai_junior_pi_full_proposal_v0.txt
```

Check results:

- PDF build passed.
- Extracted text exists.
- `pdfinfo` reports 61 pages.
- warning/error grep found no matches.
- focused text grep found the repaired build-confidence sections and canonical demo snapshot.

## Remaining Limits

The proposal is stronger but still not proof of a working product. Remaining future work:

- implement or mock the PR-01 run directory as executable evidence;
- create actual fixture files and tests;
- run direct-agent versus gated-controller comparisons;
- repeat target-reader review after a full read of the 61-page artifact.

No runtime/model-file, `.mod`/YAML, product capability, implementation readiness, funding
readiness, proposal acceptance, thesis progress, BGS correctness, or unsupervised-autonomy claim is
made.
