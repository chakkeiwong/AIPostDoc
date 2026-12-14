# Authoring-Readiness Decision Table

Date: 2026-06-12

## Decision Question

What is now authorized, if anything?

## Decision Table

| target | verdict | reason | required boundary |
| --- | --- | --- | --- |
| future comments-only authoring-readiness docket | `ALLOW_WITH_LIMITS` | L64A/B/C are balanced as V3 surfaces and v2 metadata schema exists | docket must remain prose/tables only |
| comments-only branch-preserving authoring surface | `NOT_YET_AUTHORIZED_BY_THIS_GATE` | this package authorizes only a docket/plan, not the surface itself | requires separate evidence contract and same-artifact checks |
| candidate `.mod` file | `BLOCK` | unresolved C.75 sign conflict, CBL/OBC/QE guards, no runtime entry gate | no file creation |
| YAML edit | `BLOCK` | YAML is a witness, not editable target | no key edits or replacements |
| pydsge/Dynare runtime | `BLOCK` | no model-file readiness and unresolved method/parser semantics | no runtime commands |
| singleton BGS model claim | `BLOCK` | L64B/L64C, L68B, EQ8B, and guards remain live | no corrected/final model language |
| thesis/product/funding claim | `BLOCK` | this is internal no-runtime research-control evidence only | no downstream readiness claim |

## Allowed Next Frontier

```text
BGS_COMMENTS_ONLY_AUTHORING_READINESS_DOCKET_WITH_GUARD_ELEVATION
```

The docket may decide whether to create a later comments-only authoring surface. It must not create
that surface unless the docket's own evidence contract authorizes it.

## Docket Minimum Payload

| payload item | required content |
| --- | --- |
| branch vector | L64A/B/C, L68A/B, EQ8A/B all explicit |
| guard vector | CBL, OBC/ZLB, QE observable, YAML witness, runtime no-run guards |
| row metadata | v2 fields for every row family carried forward |
| failure labels | branch deletion, guard promotion, runtime overclaim, YAML oracle promotion |
| veto checks | no `.mod`, YAML edit, executable pseudo-code, runtime, branch truth, thesis/product claims |
| next-state choice | either authorize a later comments-only surface, request same-docket repair, or block pending source/runtime permission |

## Decision Verdict

```text
ALLOW_FUTURE_COMMENTS_ONLY_AUTHORING_READINESS_DOCKET_WITH_GUARD_ELEVATION
DO_NOT_CREATE_AUTHORING_SURFACE_IN_THIS_GATE
MODEL_FILE_AND_RUNTIME_REMAIN_BLOCKED
```
