# Proposal-Wide Coherence Review After Prior-Art Repair

Date: 2026-06-18

Plan:

```text
docs/plans/ai_postdoc_proposal_wide_coherence_review_after_prior_art_repair_2026-06-18.md
```

Reviewed artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

## Verdict

```text
REPAIR_REQUIRED_BEFORE_CLOSE
```

The live proposal is now materially stronger than the earlier Workbench-centered drafts. It has a
real human problem, two concrete flagship capabilities, a buildable first slice, a serious
prior-art/tool chapter, and a benchmark contract with vetoes. It no longer reads like a pile of
governance artifacts. A skeptical reader can now see the product force: make a wrong research
action unreachable under recorded evidence and human authority.

However, the proposal still has fixable whole-document coherence risks. These are not requests for
more material. They are places where accumulated good sections can make the artifact feel less like
one proposal.

## Persona Reads

### Skeptical senior academic-industrial reviewer

The first ten pages now work. The reviewer feels the supervision pain, sees why polished prose is not
enough, and can state the product in one sentence.

Primary risk: the relationship between `AI Junior PI`, `AI PostDoc`, and `Workbench` is explained
well in Section 12, but it appears late. A reviewer may spend the first half of the document wondering
whether these are three names for one thing, a product stack, or a history of pivots.

Required repair: add an early naming/product-stack sentence in the executive summary or product
definition.

### Builder/implementer

The builder can visualize a first slice: run directory, five functions, protected wrapper, absent
`review_packet.md`, absent `.mod`, and tests. This is the strongest improvement over earlier drafts.

Primary risk: the late architecture/build material is long enough that the builder may wonder which
section is the canonical implementation order: Architecture, Layer 4 Architecture, Concrete MVP
Blueprint, Build Plan, Unified Control Plane, or Roadmap.

Required repair: add a short route sentence before the detailed architecture sequence, telling the
reader how to read the sections: architecture gives the mechanism, MVP blueprint gives Monday
morning implementation, build plan gives work packages, roadmap gives calendar.

### Vaporware-tired panelist

The prior-art chapter now helps rather than hurts. It treats existing tools as serious and uses the
named-tool protected transition to show the missing control layer.

Primary risk: duplicate or near-duplicate late sections can revive the old artifact-pile feeling. In
particular, `Adoption Path` and `Adoption And Trust Path` appear as two adjacent sections with
overlapping purpose. The content is good, but the section split feels like an editing scar.

Required repair: merge or rename the adoption material so the final movement feels deliberate.

### Educated outsider

The outsider can understand the pain and the core claim. The BGS case is now self-contained enough:
the point is not BGS lore, but how ambiguity, code witnesses, diagnostics, and no-run boundaries
change the next allowed action.

Primary risk: the reader may not remember the requested decision after the long middle. The opening
states a six-month rough-prototype request, but the closing returns to the dream rather than the ask.

Optional repair: add one closing sentence tying the memorable ending back to the six-month prototype
decision.

### Friendly skeptical colleague

The colleague would not say this is just a weekend CLI anymore. The proposal has moved from slogan
to buildable product thesis.

Primary risk: the proof boundaries are honest but short. They are fine as long as they do not become
the final emotional note. The closing currently prevents that by returning to the human interval.

No required repair here.

## Same-Artifact Repair Plan

1. Add early product-stack language:

```text
AI Junior PI is the first product face; AI PostDoc is the broader program/control plane; Workbench is
the mechanism layer.
```

2. Add a reader route before the architecture/build sequence:

```text
Architecture explains the mechanism, Concrete MVP Blueprint shows Monday morning, Build Plan
assigns work packages, Roadmap assigns months.
```

3. Repair the adoption-section split by renaming the first late adoption section to a concrete first-use
scenario, or merging it into the trust path.

4. Optionally strengthen the closing with a final sentence that returns to the six-month ask without
turning the ending into administration.

## Non-Claims

This review does not certify proposal acceptance, funding readiness, implementation readiness,
product capability, benchmark execution, AI PostDoc win over existing tools, final dependency
selection, BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML
authorization, or unsupervised autonomy.
