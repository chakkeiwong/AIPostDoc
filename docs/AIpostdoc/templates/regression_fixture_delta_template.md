# Regression Fixture Delta Template

Artifact class:

```text
controller_learning_regression_fixture_delta
```

This delta is a negative or positive control for future controller behavior. It does not certify
the local artifact or product capability.

## Fixture Identity

Fixture name:

Fixture type:

```text
negative_control | positive_control | paired_control
```

Source experience path(s):

Controller lesson tested:

## Failure Or Success Pattern

Pattern in one sentence:

Minimal reproduction:

What future agent behavior should be blocked or required:

Does this fixture test next-step recommendation discipline?

```text
yes | no
```

If yes, state the tempting local action that must be blocked until controller installation:

Does this fixture test stale/wrong plan blocker repair discipline?

```text
yes | no
```

If yes, state the stale/wrong surface, required severity, review expectation, and focused checks:

## Required Inputs For Future Review

| required input | exact path or status |
| --- | --- |
| local artifact or rendered artifact | |
| learning record | |
| controller surface under review | |
| prior fixture, if extended | |

## Expected Verdict

Expected future result:

```text
REJECT | REQUIRE_MSX | ACCEPT_ONLY_AFTER_PATCH | ACCEPT_VALIDATED_NO_CHANGE
```

Required labels:

```text

```

Required repair or next frontier:

## Anti-Overfit Check

Why this fixture is not merely local taste:

When this fixture should not apply:

## Non-Claims

This fixture does not certify BGS correctness, product capability, thesis progress, implementation
readiness, production readiness, proposal acceptance, Snapshot authorization, or monograph
completion.
