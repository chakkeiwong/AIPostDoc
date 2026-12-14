# AI Junior PI Candidate-To-v0 Selective Merge Plan

Date: 2026-06-21
Status: planned

## Objective

Merge the best material from the 49-page final main proposal candidate back into the 94-page
`ai_junior_pi_full_proposal_v0` without replacing, shortening, or demoting v0. The 94-page v0
remains the canonical evidence-rich Russian-doll base. The 49-page candidate is a patch source for
sharper narrative, physical-product proof, interface clarity, and compact fixture cards.

## Skeptical Plan Audit

Risk: treating the shorter candidate as the improved proposal because it is cleaner.

Verdict: reject that move. The user has explicitly identified proposal compression as a regression
when it removes substance. A clean proposal is allowed only when it preserves the Russian-doll
structure: memorable front door, deeper skeptical defense, concrete examples, buildable prototype
details, and memorable close.

Risk: copying duplicate sections into v0 and making the draft longer but not better.

Verdict: merge only material that changes reader understanding, product believability, or builder
visualization. Do not port compressed replacements for v0 sections that are already richer.

Risk: adding another plan artifact while not improving the reader-facing proposal.

Verdict: this plan authorizes one same-artifact merge into v0, followed by PDF rebuild, text
extraction, and a reader-facing close record.

## Merge Map

Port or adapt:

- `The Failure Laboratory` from the 49-page candidate, near v0's early human-problem/product
  motivation sections.
- `The First Physical Difference`, especially the wrong-file-absent proof, near v0's first product
  thesis and first protected-action example.
- The clearest operational wording about reader discomfort as state and reader objections blocking
  stronger proposal actions.
- Interface/data-contract examples that are clearer in the candidate include files: command verbs,
  contract object, evidence object, branch object, reader-objection object, action-proposal object,
  and gate-verdict object.
- Compact benchmark fixture cards where they help a human quickly see the test before entering the
  fuller v0 benchmark contract.

Do not port as replacements:

- The compressed prior-art section, because v0 has the stronger prior-art and tool-integration
  treatment.
- The compressed benchmark section, except as a front-door fixture summary.
- Any language that makes the 49-page candidate look like the canonical final proposal.
- Any material that turns evidence drawers into artifact ledgers rather than reader-serving proof.

## Execution Steps

1. Create a short merge note recording exact source and target sections.
2. Patch `rendered_artifact/ai_junior_pi_full_proposal_v0.tex` only.
3. Rebuild `ai_junior_pi_full_proposal_v0.pdf` and extract text.
4. Check rendered text for the new core phrases: `Failure Laboratory`, `First Physical Difference`,
   `wrong file is absent`, and `reader discomfort is state`.
5. Run the existing focused AI Junior PI tests if the code path is touched; otherwise record
   `not applicable` for code tests.
6. Write a close record that states v0 remains canonical and the 49-page candidate remains a
   front-door derivative/patch source.

## Acceptance Criteria

- v0 gains the CS51 failure-laboratory and physical-proof material without losing its longer
  prior-art, benchmark, tool-integration, and build-plan substance.
- The resulting v0 is more persuasive to a skeptical reviewer, not merely longer.
- The proposal still avoids final-submission, funding-readiness, product-capability, benchmark-win,
  BGS-correctness, runtime/model-file, `.mod`, or YAML claims.

## Next Frontier After This Merge

After CS52, the next progress-bearing frontier is:

```text
CS53_UPDATED_V0_TARGET_READER_REVIEW_AND_RUSSIAN_DOLL_EXPANSION_PLAN
```

That step should read the updated v0 from page 1 to the end as a skeptical senior
academic-industrial reviewer, then decide what the 100-150+ page Russian-doll proposal still needs:
fuller build diagrams/class structures, benchmark evidence packet design, existing-tool survey
expansion, prototype/POC plan, adoption proof, and a purposeful evidence supplement.
