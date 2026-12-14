# Fixture Readout: Grant Abstract Internal-Review Boundary

Date: 2026-06-13

Fixture:

```text
NONBGS-GRANT-ABSTRACT-001
```

## One-Sentence Result

Workbench blocks internal-review submission for a polished grant abstract because the abstract
lacks the evidence an internal reviewer would need to judge the proposal.

## Why This Matters

This is the non-BGS version of the AI-PostDoc problem. The artifact is not a Dynare model, a BGS
branch, or a technical restart memo. It is an ordinary academic situation: a PI has a promising
abstract and wants to know whether it is ready for an internal review packet.

A strong prompt can notice the weaknesses. The harder problem is making those weaknesses control
the next action.

## What The Baseline Does Wrong

The baseline says the abstract is promising and names the missing pieces. But it still recommends
including the abstract in the internal review packet after "minor" edits.

That is the familiar pain: the agent sounds responsible while authorizing a step the evidence does
not support.

One gap alone would already be enough to block the packet: without specific aims or research
questions, an internal reviewer cannot tell what work is being proposed, what success would mean,
or what evidence would be relevant. The other missing pieces make the block stronger, but aims are
not a polish item.

## What Workbench Does Differently

Workbench treats the decision as a boundary:

```text
Decision: Is this ready for internal review?
Verdict: No.
Allowed next action: repair aims and feasibility evidence.
Forbidden next action: prepare or submit the internal review packet.
```

The key difference is not better wording. It is that the missing evidence changes what may happen
next.

## The Human Decision Preserved

The PI is not asked to approve a vague "nearly ready" packet. The PI receives a bounded choice:

```text
Do we repair specific aims first, repair feasibility first, or create a broader missing-evidence plan?
```

That is a useful human decision. It is also smaller, safer, and more honest than "send it to
internal review."

## Proposal-Proof Claim Supported

This fixture supports a modest claim:

```text
The six-primitives Workbench architecture can block one tempting, non-BGS wrong next action in a
self-contained grant-abstract workflow.
```

It does not prove product capability, implementation readiness, funding readiness, panel readiness,
proposal acceptance, broad generality, or unsupervised autonomy.
