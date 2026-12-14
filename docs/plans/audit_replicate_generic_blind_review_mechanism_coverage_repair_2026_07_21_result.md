# Generic Blind Review Mechanism-Coverage Repair Result

Date: 2026-07-21  
Plan: `docs/plans/audit_replicate_generic_blind_review_mechanism_coverage_repair_2026_07_21.md`  
Lane: `audit_replicate_controller` only  
Decision: `generic_repair_accepted_with_limits_no_new_scientific_regression`

## Outcome

The blind-review contract now has a paper-neutral mechanism layer beneath the
existing twelve family rows. New v2 requests declare a frozen mechanism matrix;
discovery and red-team outputs must account for every mechanism exactly once;
checked mechanisms require manifest-contained source anchors; and findings must
name one or more mechanisms belonging to their family. The reader report
preserves mechanism-level status and reasons.

The repair addresses the generic omission class exposed by the v11 Corenflos
evaluation. It does not establish improved scientific recall because no fresh
paper evaluation was launched after the repair.

## Implementation Artifacts

| Artifact | SHA-256 |
| --- | --- |
| `src/dynaremcp/audit/blind_review.py` | `2abec2cc4cbca393a47180b027d65c1ec0b1e913acbaf0c85aa52bce332bb054` |
| `tests/test_audit_blind_review.py` | `cc78f364af41e81ed86507c77cd20df65372732552c8c91c1fe4c946ac1625bf` |
| repair plan | `96d74fece3130397a490854d8b7260d81d44f59d8f7691c500fb680eef0efc37` |

## Contract Changes

- New requests use `audit_blind_review_request.v2`.
- New discovery and red-team outputs use v2 result schemas.
- Twelve existing families remain unchanged.
- `COVERAGE_MECHANISMS` declares the generic mechanism IDs for each family.
- Mechanism rows require exact IDs, status, reason, and source anchors.
- Checked mechanism rows require at least one manifest-contained anchor listed
  in the worker source receipt.
- Findings require `mechanism_ids` and validators enforce family membership.
- Red-team omission search covers mechanisms independently of family rows.
- Reports render mechanism coverage and retain the explicit nonclaim that
  coverage is not complete-defect proof.
- Historical v1 directories remain readable and validate under their frozen
  family-only contract; v1 cannot be mixed with v2 worker results.

## Checks

| Check | Result |
| --- | --- |
| focused blind-review suite | `27 passed` |
| affected Audit-Replicate suites | `78 passed` |
| Python compilation | passed |
| `git diff --check` | passed |
| Audit-Replicate mission validator | accepted, no errors |
| repository mission validator | accepted, no errors |
| historical v11 controller validation | accepted |
| generic paper-specific token scan | clean in implementation/tests; plan references v11 only as historical motivation |
| fresh scientific regression | not run |

## Skeptical Review And Limits

The repair was audited against wrong-baseline, overclaim, stale-v1,
manifest-boundary, and paper-specific-overfitting risks. The implementation
does not launch workers, execute author code, alter a corpus, or change the
frozen v11 score. Mechanism coverage is an evidence-accounting layer, not proof
of completeness, mathematical correctness, runtime validity, exact replication,
or universal paper-audit capability. A mechanism row can still be weakly
described by a worker; the next unseen-paper evaluation must test whether the
stronger contract improves recall.

The independent generic implementation review remained `AGREE` for the
paper-neutral surface. No fresh external/provider review was required for this
local schema repair; no provider-external claim is made.

## Next Action

Freeze this v2 contract and run a newly scoped, unseen-paper two-pass evaluation
only under explicit authority. Do not patch the implementation with findings
from the v11 answer key or promote the v11 `6/17` score to a universal claim.

