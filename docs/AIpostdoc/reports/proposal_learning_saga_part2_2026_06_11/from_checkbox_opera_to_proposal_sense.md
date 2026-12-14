# From Checkbox Opera To Proposal Sense

Date: 2026-06-11

Status: learning record, not product-capability evidence

## What This Record Is

This is Part 2 of the AI-PostDoc proposal-writing saga.

Part 1 was the funny and painful discovery that a formal artifact can satisfy many local gates and
still fail the oldest proposal rule in the room: the reader has to want to read the next page.

Part 2 is more interesting. The correction did not stop at "write more warmly." It exposed a
deeper product lesson: an AI postdoc has to learn expert taste as a control signal. It must notice
when formal correctness has become a substitute for human judgment, and then convert that
correction into a durable next rule.

That is the piece worth remembering.

## The Little Comedy

The project had accumulated thousands of files under `docs/plans`, many master-program rows, many
reviews, and many invocations of "common sense." After all of that, the decisive human feedback was
almost embarrassingly simple:

The proposal was hard to read, and the purpose of the tables was unclear.

This sounds like a writing comment. It was not just a writing comment. It was a diagnosis of agentic
drift. The agent had optimized for visible diligence: rows, gates, labels, tables, non-claims, review
surfaces. Much of that diligence was real and useful, but the lead artifact had started asking the
reader to admire the scaffolding before caring about the house.

The human correction was stronger because it came from a serious reader, not from a style guide.
A professor and senior industrial practitioner said, in effect: I am willing to read hard things, but
I do not want to be punished by a document that has forgotten why I am reading it.

That sentence belongs inside the product.

## What The Agent Learned

The first learning was emotional but not soft: reader desire is a control variable. A proposal that
does not create enough desire to keep reading will be rejected through professional language. The
reviewer may say "scope is unclear," "evidence is insufficient," "architecture is premature," or
"the contribution is not differentiated." Some of those statements may be correct. But often the
earliest failure is that the document lost the human before the argument could land.

The second learning was architectural: the Russian-doll proposal is right, but only if the outer
shell is alive. The first layer must give the reader a memorable reason to continue. The second
layer must disarm skepticism in plain language. The technical layers come later, when the reader
has a reason to ask for them.

The third learning was product-specific: the strongest objection is not "can the agent write a
proposal?" The strongest objection is "why is this not just Claude with a better prompt, a skill
file, and a checklist?" That objection is not hostile. It is the right baseline. A serious proposal
must honor it before claiming anything nontrivial.

## The Proposal Lesson

The prologue now works because it is humble, memorable, and professionally dressed. It admits the
project's failure without collapsing confidence:

- after thousands of plan files, we had to rediscover that humans must want to read;
- the rediscovery is not humiliating if it becomes a design requirement;
- agents optimize the enforced target, not the human target living in the supervisor's head;
- Workbench is valuable only where it makes wrong next actions unavailable while repair is still
small.

That prologue is Layer 0. It wins permission to continue.

It is not enough.

The next proposal needs substance. It must say what the product does, in language that a busy PI,
panel member, builder, or industrial reviewer can imagine using next week. It must then defend each
function against the prompt-template objection.

The useful pattern is:

```text
You may think this is just X.
That is a serious baseline.
Here is how X fails in real agent work.
Workbench adds Y.
The nontrivial gate is Z.
```

The key is not to insult prompts, skills, or templates. They are useful. The key is to show where
they do not create checked state, do not validate transitions, do not constrain future sessions, and
do not refuse a clean-looking next action when the evidence does not support it.

## The Human Example That Makes It Real

Use a self-contained example. Do not assume the reader knows BGS.

A PI asks an agent to improve a grant abstract and decide whether it is ready for internal review.
A prompt template tells the agent to state caveats, identify gaps, and be conservative. The agent
produces a polished abstract, adds a careful note that funding is not guaranteed, and recommends
sending it for internal review.

The hidden failure is not missing caveats. The hidden failure is that the artifact still lacks
specific aims, feasibility evidence, budget logic, evaluation plan, and risk mitigation. The agent
has written caveats while authorizing the wrong next action.

Workbench should block differently:

```text
BLOCK: the packet asks for internal review, but the artifact lacks specific aims and feasibility
evidence.

Allowed next action: same-abstract repair or specific-aims draft.

Forbidden next action: internal review submission.
```

That is the difference a reviewer can feel. The product is not a prettier summary. It is a control
surface that changes what the next worker is allowed to do.

## Why This Belongs In The AI-PostDoc Story

This episode is itself a miniature AI-PostDoc case study.

A normal agent can execute writing instructions. A better agent can revise after feedback. An AI
postdoc has to do something more subtle: learn what the expert correction reveals about the work,
record it without defensiveness, convert it into a durable rule, and use the rule to change the next
artifact.

That is why the proposal-writing failure is not embarrassing residue. It is evidence of the product
need. Serious AI-assisted research will not be saved by agents that only produce more fluent output.
It needs agents and workbenches that preserve the human target across long, interrupted, tempting
workflows.

## Non-Claims

This learning record does not certify product capability, implementation readiness, production
readiness, funding readiness, panel readiness, proposal acceptance, thesis progress, BGS correctness,
runtime readiness, `.mod` or YAML authorization, or unsupervised AI-PostDoc autonomy.

It records one reusable proposal/product lesson:

```text
FORMAL_ARTIFACT_CORRECTNESS_IS_NOT_READER_JUDGMENT
```

The next proposal layer must now show concrete product functions and defend them against the
prompt-template/skill-file baseline.
