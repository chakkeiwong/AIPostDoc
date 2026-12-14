# AI Junior PI Final-Dossier Shape Decision

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_final_dossier_shape_plan_2026-06-19.md
```

Artifact context:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Current PDF status:

```text
LOCALLY_PERSONA_REVIEWED_FIRST_FULL_DRAFT_CANDIDATE_WITH_LIMITS
```

Decision verdict:

```text
FINAL_DOSSIER_SHAPE_DECIDED_LOCAL_ONLY_WITH_LIMITS
```

## Decision In One Sentence

The next package should be a reader-first 45-60 page main proposal supported by a purposeful
evidence supplement, not a single undifferentiated 100-150 page wall and not a short pitch.

## Why This Is The Right Shape

The reviewer needs two gifts at once. First, they need a document that makes them want to keep
turning pages: human problem, product promise, two serious capability stories, and the feeling that
the team knows what is hard. Second, they need enough build and evidence detail to believe the
proposal is not a prompt template wearing a lab coat.

The current 94-page PDF contains much of that material, but it is not yet shaped for final
submission. It is evidence-rich. That is good. It is also dense enough that a busy panel member can
start feeling that the document is asking them to manage our artifacts for us. That is dangerous.

So the package should use a Russian-doll architecture:

1. The outside layer is memorable and human: the ten-minute supervision problem and the junior-PI
   interval the product tries to create.
2. The second layer lowers the guard: why bad-paper reconstruction and proposal development are
   real work, and why prompt/skill/tool baselines are not enough.
3. The third layer shows construction: control loop, state objects, command surfaces, validators,
   benchmarks, prior art, and adoption path.
4. The fourth layer is the evidence supplement: proof slices, replay packages, comparator templates,
   reviews, and exact file-level evidence for readers who ask "show me."
5. The final layer returns to memory: a concise closing that tells the reviewer what decision is being
   requested and what would count as failure.

## Package Architecture

| package part | target length | purpose | status |
| --- | ---: | --- | --- |
| Main proposal | 45-60 pages | Persuade a skeptical senior reader that a six-month rough prototype is worth building and testing | `NEXT_WRITE_FRONTIER` |
| Evidence supplement | 40-80 pages, adjusted to venue | Let a diligent reviewer inspect proof slices, benchmark fixtures, tool comparisons, and validation records without interrupting the main narrative | `DERIVE_FROM_CURRENT_DRAFT_AND_PACKET` |
| Current 94-page v0 PDF | preserved as technical first-draft source | Keep the full local argument and evidence-rich draft available while extracting the final reader-first version | `NOT_FINAL_DOSSIER` |
| Packet index | short route map | Tell readers where each skeptical question is answered | `KEEP_AND_REFRESH_AFTER_EXTRACTION` |
| Target-format adaptation | variable | Rebalance main/supplement lengths once venue rules, page limit, and review style are known | `REQUIRES_NEXT_DECISION` |

## Main Proposal Disposition

| current material | final main proposal action | supplement action |
| --- | --- | --- |
| Front matter and status | rewrite into a clean submission front door with one requested decision and honest status | preserve current status history in packet |
| Executive summary | keep, sharpen, and make it less like a table of contents | none |
| Ten-minute door knock | keep near the front; this is the emotional engine | none |
| Product definition and product mornings | keep; compress only if repetition appears | move detailed variants to supplement if needed |
| Capability 1, bad-paper reconstruction | keep as flagship; preserve the BGS story but translate artifact names into human stakes before naming files | put detailed BGS proof-path tables and packages in supplement |
| Capability 2, proposal/paper development | keep as flagship; make the story and reader-pull mechanism vivid | put long review ledgers and local iteration history in supplement |
| Additional capabilities | keep only as a roadmap after the two flagship capabilities have earned trust | use supplement for longer capability backlog |
| Concrete MVP blueprint | keep in main; make builder visualization central | put object schemas, command examples, and validator details in supplement unless essential |
| Prior art and tools | keep a strong but readable survey in main | put longer tool notes, repository details, and selection notes in supplement |
| Benchmark contract | keep exact success/failure logic in main | put fixture files, scoring rubrics, and replay manifests in supplement |
| Evidence drawers | compress into a guided reader path | expand as named evidence supplement sections |
| Limits and missing proof | rewrite as brave tests and decision discipline, not defensive non-claim prose | preserve exact non-claim ledger in supplement |
| Closing | keep short, memorable, and decision-oriented | none |

## Evidence Supplement Rule

Appendix and evidence material must earn its place by answering a human question:

| reader question | allowed evidence |
| --- | --- |
| Is this just a prompt or skill file? | protected-action proof slices, baselines, scorecards, and side-effect absence checks |
| Could a builder implement it? | component map, state objects, command surface, validator behavior, tickets, and first tests |
| Is the BGS example real or just lore? | BGS failure archaeology, branch-preservation evidence, and translated proof path |
| Are existing tools already enough? | prior-art survey, integration map, and comparator design |
| How will we know if it works? | benchmark contract, fixtures, scoring rubrics, and stop rules |
| Would a senior PI use it? | supervision-interval rehearsal, packet usefulness criteria, and adoption path |

Anything that does not answer such a question should be cut, summarized in one paragraph, or moved
to a non-credit archive. File names should appear only after the reader understands why the file
matters.

## Page Target For The Main Proposal

| part | target pages | purpose |
| --- | ---: | --- |
| Opening, product thesis, requested decision | 3-5 | make the reader want to continue |
| Human problem and product definition | 5-7 | establish the supervision-interval pain and product boundary |
| Flagship capability 1 | 8-10 | show bad-paper reconstruction as serious junior-PI work |
| Flagship capability 2 | 7-9 | show proposal/paper development as reader-pull engineering, not style editing |
| MVP architecture and build plan | 10-14 | let a builder visualize Monday morning implementation |
| Prior art, integration, and nontriviality | 6-8 | answer "why not download X or use a prompt?" |
| Benchmarks and adoption path | 6-8 | define success, failure, and safe rollout |
| Evidence guide and closing | 3-5 | route the skeptical reader and leave a memorable decision ask |

This gives a natural 48-66 page range. The working target should be 45-60 pages unless a target
venue demands otherwise.

## What Not To Do Next

- Do not call the current 94-page PDF the final proposal.
- Do not expand the document merely to look proposal-sized.
- Do not hide the missing held-out benchmark and product-readiness proof.
- Do not fill appendices with file registries whose emotional effect is "please audit our chores."
- Do not send repository-local material to an external reviewer or Claude without a separate
  disclosure authorization.

## Recommended Next Frontier

```text
FINAL_MAIN_PROPOSAL_EXTRACTION_OR_TARGET_FORMAT_AND_EXTERNAL_REVIEW_DECISION
```

The safest local next action is to extract and rewrite a final-main-proposal candidate from the 94-page
v0, using this shape decision as the constraint. If the user wants a specific target call or external
reviewer route, target-format and disclosure authorization should come first.

## Non-Claims

This decision does not claim final proposal status, final submission dossier status, external
independent review, funding readiness, proposal acceptance, product capability, benchmark
completion, AI Junior PI superiority over baselines, BGS correctness, thesis progress, external
disclosure authorization, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy.
