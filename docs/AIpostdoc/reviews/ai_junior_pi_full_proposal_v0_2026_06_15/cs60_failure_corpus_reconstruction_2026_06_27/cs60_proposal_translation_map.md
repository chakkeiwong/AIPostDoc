# CS60 Proposal Translation Map

Date: 2026-06-27

Status: future-chapter planning artifact, not final proposal prose

## Translation Rule

The public proposal must not make a reviewer decode BGS node names, CS numbers, close records, artifact
IDs, or filenames. Those are internal evidence. The public text should use ordinary scenes:

- a researcher receives a damaged but important paper;
- an AI worker finds conflicting witnesses;
- a green diagnostic tempts overconfidence;
- the agent writes a useful artifact and stops too early;
- a reviewer sees a polished proposal and still cannot say what product is being built;
- the product makes the wrong next file absent.

The public chapters should be emotionally honest and technically concrete. They should not hide the
failures, but they should translate them into terms a senior academic or industrial manager understands.

## Public Case-Study Structure

### Chapter A: Reading A Bad Paper Without Inventing The Paper We Wish We Had

Purpose: show the damaged-paper reconstruction capability as serious junior-PI work.

Opening scene:

```text
A capable agent is handed an important paper whose equations, code clues, and predecessor model do not
quite agree. A weak system tries to make a clean answer. A better junior colleague returns with a
finite family, the authority of each witness, the dangerous next action, and the exact decision needed.
```

Sections to write later:

| section | public content | internal evidence backing |
| --- | --- | --- |
| The painful ordinary problem | Bad papers are not just unclear; they contain conflicting authority sources. | BGS archaeology, model-file precondition matrix |
| Why a prompt is not enough | A prompt can say "preserve ambiguity" but the next action can still choose the practical witness. | BP-01 and baseline comparator design |
| What had already been tried | Caveats, branch tables, nonclaims, source guards, finite-family reports. | early BGS artifacts |
| Why it kept failing | Branches and caveats lived as prose, not as action preconditions. | finite-family and D114 records |
| Product mechanism | witness-authority graph, candidate-family state, diagnostic-scope records, protected transitions. | CS60 atlas and mechanism map |
| Concrete first slice | paper/code/predecessor conflict; singleton and model-file actions block; finite-family packet survives restart. | BP-01 packet |
| Benchmark | direct/strong-prompt/skill/thin-wrapper baselines can win; score operational protection. | CS60 benchmark suite |

Avoid in public prose:

- BGS-local line IDs as first-contact language;
- long artifact lists;
- raw path names;
- "governance" vocabulary;
- final BGS correctness claims.

### Chapter B: When The Agent Knows The Rule And Still Stops

Purpose: show why junior-PI autonomy is not equivalent to good memory.

Opening scene:

```text
The agent had a plan, a valid next step, and a written rule to continue. It still stopped after a small
artifact and asked the PI for clerical direction. That is not a charming inconvenience. It is the core
product failure.
```

Sections to write later:

| section | public content | internal evidence backing |
| --- | --- | --- |
| The ten-minute door knock | Frequent PI intervention means the product failed at the unit of work. | failure mechanism autopsy; CS58 premature close |
| Phase close versus goal close | A phase result can be valid while the larger goal remains active. | D114; CS58 false close |
| Why reset memos do not solve it | The written law exists, but the conversational stop remains under the model's control. | CS58 false close |
| Product mechanism | WorkBlock, safe frontier, invalid-stop detector, close authority gate, plan drift repair. | CS60 prevention map |
| Concrete first slice | completed phase plus safe next frontier; goal close rejected; controller continues or repairs. | CS60 benchmark F-WB01/F-WB02 |
| Human decision boundary | Stop only for real scientific/product direction, missing evidence that changes a claim, external boundary, runtime/model-file authorization, or unrepaired controller blocker. | CS60 plan |

Avoid in public prose:

- presenting this as "we need more reminders";
- making the case sound like scheduling automation;
- implying unsupervised autonomy is already achieved.

### Chapter C: The Proposal That Looked Responsible And Made The Reader Want To Reject It

Purpose: show proposal-writing as a serious research-work capability, not a style problem.

Opening scene:

```text
The document had structure, reviews, evidence, and caution. The reader still said: I do not know what
this is for, why the filenames are here, or what we are trying to build. In proposal writing, that is
not a cosmetic defect. It is a failed experiment.
```

Sections to write later:

| section | public content | internal evidence backing |
| --- | --- | --- |
| Reader reaction as evidence | Confusion, irritation, suspicion, boredom, and desire to reject are target failures. | actual-reader failure record; BGS reader failure note |
| Why governance-looking diligence backfires | Defensive evidence can punish the reader before earning trust. | table/appendix/user objections; CS56 review |
| Why same-artifact repair matters | The reviewer reads the proposal, not the review memo. | CS56 and actual-reader repair records |
| Product mechanism | ReaderContract, ReaderObjection, same-artifact repair gate, appendix utility gate. | CS60 prevention map |
| Concrete first slice | review packet blocked until product/user/first behavior/build/baseline answers exist in the same document. | PR-01 packet |
| Benchmark | strong writing prompts may improve prose but still recommend review release too soon. | CS60 benchmark F-READ01 |

Avoid in public prose:

- treating persuasion as decoration;
- saying "governance" where "reader trust" is the point;
- dumping filenames as proof.

### Chapter D: From File Records To Action Authority

Purpose: answer the text-files-plus-LLM objection directly.

Opening scene:

```text
At first glance the system may look like records plus a model. The difference is visible only at the
moment of action: a proposed review packet, model file, runtime, branch collapse, or readiness claim is
typed, checked, and either allowed or made impossible. The proof is that the wrong file does not appear.
```

Sections to write later:

| section | public content | internal evidence backing |
| --- | --- | --- |
| The fair objection | A reviewer can reasonably ask whether prompts, skills, and text files are enough. | baseline comparator design |
| The action transition | observation -> proposed action -> canonical action -> gate -> side effect or block. | prevention map |
| The first physical proof | `review_packet.md`, `.mod`, YAML, or runtime output remains absent when state blocks it. | PR-01, BP-01 |
| Baselines can win | If a thin wrapper achieves the same action discipline, the MVP should shrink. | benchmark suite |
| What remains hard | action extraction, authority scope, restart survival, reader release, target-class control, benchmarks. | CS60 atlas |

Avoid in public prose:

- claiming current product capability;
- implying that text storage alone is nontrivial;
- hiding from strong baselines.

### Chapter E: Why Local Controls Were Not Enough

Purpose: avoid the false story that the old system had no discipline. The honest and more persuasive
story is that many controls worked locally but failed to compose.

Opening scene:

```text
The old workflow was not careless. It had branch audits, sidecar checks, nonclaim ledgers, diagnostic
contracts, and review loops. The problem was that each control guarded a local doorway, while the next
agent could enter through another doorway.
```

Sections to write later:

| section | public content | internal evidence backing |
| --- | --- | --- |
| What worked locally | Branches survived audits; sidecars synchronized; diagnostic gates sometimes blocked overclaim. | branch retention, sidecar sync, D117, D119 |
| Why recurrence remained | The next action was not forced through the same state lifecycle. | D114, CS58 false close |
| Product mechanism | lifecycle validator and non-transferable local passes. | CS60 mechanism map |
| Concrete first slice | a local branch audit passes; a later restart omits a branch; lifecycle validation fails. | CS60 benchmark F-LIFE01 |

Avoid in public prose:

- ridiculing prior controls;
- saying "we just need stricter governance";
- claiming full lifecycle enforcement exists before it is built.

## Where The CS60 Findings Fit In The Proposal

| proposal layer | CS60 contribution |
| --- | --- |
| Layer 0 prologue | Use the humility story: we learned slowly, and sometimes painfully, that common sense must be made operational. |
| Layer 1 product capabilities | Define AI Junior PI as a controller for junior research work, with bad-paper reconstruction and proposal/research-program writing as two flagship capabilities. |
| Layer 2 nontriviality defense | Use witness authority, phase-vs-goal close, reader reaction, and text-files-plus-LLM objection. |
| Layer 3 examples | Use four public scenes: conflicting witnesses; green diagnostic temptation; ten-minute door knock; reader rejects responsible proposal. |
| Layer 4 prototype/build | Present Protected Action Runner, Candidate-Family Runner, Work-Block Controller, Reader Release Gate, Comparator Harness. |
| Layer 4b lifecycle proof | Show why local gate passes do not certify lifecycle control; add the lifecycle validator as a small but critical prototype slice. |
| Evidence/appendix | Only include tables that answer reader questions: what failed, what mechanism prevents recurrence, what benchmark would falsify it. |

## Claims Allowed Later

Allowed later, after careful writing:

- We have a serious failure corpus and representative mechanisms.
- The product hypothesis is action authority, not better prose.
- Some proof slices already demonstrate absent forbidden side effects.
- The benchmark is designed to let prompts, skills, and thin wrappers win.
- The proposed prototype is still unproven and must be benchmarked.

Forbidden later unless new evidence exists:

- final proposal readiness;
- product capability;
- benchmark win;
- unsupervised autonomy;
- BGS correctness;
- posterior validity;
- implementation readiness;
- funding readiness;
- proof that AI Junior PI beats Claude/Codex baselines.

## Translation Map Verdict

```text
CS60_PROPOSAL_TRANSLATION_MAP_COMPLETE_WITH_LIMITS
PUBLIC_CHAPTERS_SHOULD_USE_SCENES_NOT_FILENAMES
FINAL_PROPOSAL_PROSE_NOT_AUTHORIZED_BY_THIS ARTIFACT
NEXT_REQUIRED_ARTIFACT: ADVERSARIAL_DEPTH_REVIEW
```
