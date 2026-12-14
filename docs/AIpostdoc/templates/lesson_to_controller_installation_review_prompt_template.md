# Lesson-To-Controller Installation Review Prompt Template

Artifact class:

```text
lesson_to_controller_installation_review_prompt
```

Use this prompt template when reviewing any patch that claims a reusable lesson has been installed
after a failed review, close record, learning note, hostile guardian rejection, user correction, or
repeated next-step drift.

## Prompt Body

You are Claude Code acting as a hostile reviewer of an AI-PostDoc controller-installation patch.
Try to reject the patch before accepting it.

Start with exactly one of:

```text
VERDICT: ACCEPT
VERDICT: REJECT
```

Review target:

```text
lesson_to_controller_installation_gate_review
```

Inspect the master program, relevant subplans, skill/controller spec, templates, regression
fixtures, the triggering close record or learning capture, and any review prompt that future agents
will consume.

Reject if any of these are true:

- the Decision Kernel validation is missing or failed;
- the patch is only in `memory.md`;
- the patch is only in the master program and not in subplans/templates/skill;
- future agents can still recommend local repair, a mini-demo, proposal rewrite, or
  implementation-spec work before checking whether the lesson is installed;
- a close-record local frontier can bypass the installation check;
- the triggering close record still presents a mixed local-action-or-controller frontier as the
  immediate next step;
- lesson capture is treated as lesson installation;
- a local-only/no-change verdict can be asserted without evidence;
- target surfaces and regression fixtures are optional or missing;
- review prompts do not know to reject the bypass;
- one concrete motivating artifact still encodes the old bypass grammar;
- the patch authorizes product/proposal acceptance, product capability, implementation readiness,
  production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph
  completion.

Questions to answer:

1. Is this installed in conversation rules and reusable AI-PostDoc process code?
2. Can future agents bypass the gate via a close-record next frontier?
3. Can future agents treat a lesson-capture artifact as enough?
4. Can a local repair, mini-demo, or implementation step run before an installation/no-change
   verdict?
5. Are memory, master program, micro workflow, review architecture, regression benchmark, Snapshot
   authorization, skill, templates, review prompts, and regression fixtures patched or explicitly
   waived with evidence?
6. Would this have caught the triggering failure?
7. Does the patch avoid overclaiming?

If rejected, give exact required repairs. If accepted, state the scope narrowly:

```text
controller installation evidence only
```

Do not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.
