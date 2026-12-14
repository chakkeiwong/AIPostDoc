# BGS Failure Archaeology Repair Review

Date: 2026-06-15

Artifact reviewed:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Sidecar reviewed:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bgs_failure_archaeology_matrix.md
```

## Review Question

Does the proposal now show enough concrete BGS failure archaeology to reduce the prior superficiality
risk in Capability 1?

## Verdict

```text
LOCAL_PASS_BGS_GROUNDING_REPAIR_WITH_LIMITS
```

## What Improved

The proposal no longer treats bad-paper reconstruction as a generic timing-ambiguity example. It now
names the BGS-derived failure classes:

- line-64 source/code witness conflict;
- line-68 and EQ8 comparator retention;
- CBL/OBC/ZLB/QE/YAML guard blockers;
- zero-residual diagnostic overread risk;
- branch-stress scope limits;
- eight-candidate finite-family endpoint;
- actual-reader rejection of a technically honest but unreadable report;
- restart memory located in a sidecar rather than the artifact future agents open.

The product mechanisms are now tied to these failures:

- witness authority graph;
- branch-family manager;
- guard ledger;
- diagnostic-scope classifier;
- candidate-family manager;
- restart block injector;
- same-artifact human-readable repair.

## Human-Readability Check

The new section `BGS Failure Archaeology: Pain To Product Mechanism` is written as a short sequence
of pains rather than a table or filename ledger. It is more persuasive than the prior generic
fixture because it lets the reviewer feel the research trap: the helpful agent wants to clean the
story, while the product must preserve the unresolved state.

Residual risk: this is still a proposal-body repair, not a full worked BGS evidence drawer. A fresh
target-reader read is still required before claiming that the whole proposal is convincing.

## Build-Specificity Check

The proposal now gives a builder-visible first slice:

```text
juniorpi reconstruct bgs_mini_packet/
--goal "branch-preserving candidate implementation proposal"
--no-run --no-model-files --duration 90m
```

The expected state objects and validators are named. This is more buildable than the prior text,
but it does not prove the modules exist.

## Focused Checks

| check | result |
| --- | --- |
| PDF compiled | `PASS`: 49 pages |
| text extraction | `PASS` |
| strict warning/error grep | `PASS`: no matches |
| BGS archaeology section present | `PASS` |
| BGS miniature fixture present | `PASS` |
| witness authority graph present | `PASS` |
| finite-family endpoint language present | `PASS` |
| literal command options render in extracted text | `PASS` |

## Non-Claims

This review does not claim product capability, implementation readiness, executable fixture
existence, funding readiness, proposal acceptance, BGS correctness, thesis progress,
runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy.
