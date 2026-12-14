# V27 Failure-Regression Audit Against Registered Failures

Date: 2026-07-08

Audited artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.tex
```

Failure register:

```text
docs/AIpostdoc/audit_replicate_controller/failure_mode_register.md
```

## Verdict After Rebuild

```text
V27_FAILURE_REGRESSION_PASS_WITH_IMPLEMENTATION_AND_LONGFORM_LIMITS
```

The audit initially found that V27 did not make two newly registered failures
visible enough in the report body:

- FM15: too-small-document regression disguised as quality control;
- FM16: artifact-list regression disguised as evidence rigor.

These were fixable in the report body. The report was patched and rebuilt with
a new section in Part V:

```text
The two regressions this version must not use
```

The section explicitly forbids passing V27 by becoming too small to be useful
or by replacing explanation with artifact lists. The rebuilt PDF text contains
the new section and the exact anti-regression language.

## Row-By-Row Audit

| ID | Failure mode | V27 status before repair | Evidence in V27 | Required repair |
| --- | --- | --- | --- | --- |
| FM01 | Early stop despite open frontier | Pass with implementation limit | Endpoint/invalid-stop chapter specifies state, verdicts, kill tests. | None for report body. |
| FM02 | Checkpoint mistaken for completion | Pass with limit | V27 final boundary says checkpoint, not final memoir/product. | None. |
| FM03 | Artifact/PDF mistaken for substance | Pass | Objective-delta chapter and audits reject PDF-only progress. | None. |
| FM04 | Governance text substituted for executable control | Pass with implementation limit | Design chapters convert rules into state/artifact/check/test contracts. | None for body. |
| FM05 | Design slogan without mechanism | Pass after Phase 65 | Mechanism chapters include contracts, validators, kill tests, residual risks. | None. |
| FM06 | Source/foundation skipped before debugging | Pass | Foundation/source gate chapter includes source/corpus/equation/notation/code contract. | None. |
| FM07 | Exact-replication blocker treated as endpoint | Pass | Candidate/best-reconstruction chapter requires ranked candidates and reconstruction. | None. |
| FM08 | Proxy metric promoted to higher claim | Pass | Evidence-class/validation-rung chapter includes promotion bridges and vetoes. | None. |
| FM09 | Review gate treated as truth or permission | Pass | Review-scope chapter includes target-class nontransfer and rendered veto. | None. |
| FM10 | Corpus enumeration mistaken for absorption | Pass with limit | Corpus chapter and boundary state enumeration is not line-by-line reading. | None. |
| FM11 | Human-readable report confused with governance package | Pass with limit | V27 is mostly prose; object lists are now explicitly framed as contracts, not evidence walls. | None after Phase 66 patch. |
| FM12 | Protected boundary confused with paralysis | Pass | Protected-action chapter distinguishes blocked actions from safe local work. | None. |
| FM13 | V26 structure mistaken for design repair | Pass | Prologue and failure-register chapter name V26 as failure evidence. | None. |
| FM14 | Implementation surface overclaimed as product | Pass | Final boundary and one-command chapter preserve substrate/product boundary. | None. |
| FM15 | Too-small-document regression | Pass with longform limit | V27 now explicitly states that smaller is not automatically better and that compression is not progress when obligations remain open. | None after Phase 66 patch. |
| FM16 | Artifact-list regression | Pass with limit | V27 now states that implementation-object lists are contracts surrounded by prose, not evidence walls. | None after Phase 66 patch. |

## Pass/Partial/Fail Counts After Repair

```text
pass_or_pass_with_limit: 16
partial_pass: 0
partial_fail: 0
not_applicable: 0
```

## Body Repair Completed

V27 was patched near the beginning of Part V, before the mechanism chapters,
with a failure-regression gate that says:

1. V27 must not pass by becoming smaller and safer-looking while omitting
   substance.
2. V27 must not pass by replacing explanation with artifact lists.
3. The design lists in V27 are implementation contracts and must remain
   surrounded by causal prose, examples, validators, and residual risks.
4. Future audits should fail any report that regresses to either trick.

## Rebuild And Check Evidence

```text
latexmk: passed, 74 pages, 374119 bytes
pdftotext: passed
wc -w: 17,423 words
rendered text scan: anti-regression section found
python3 -m pytest tests/test_audit_replicate_cli.py: 35 passed
audit-replicate mission-control validator: accepted
global AI Junior PI mission-control validator: accepted
```

## Remaining Limits

The audit passes the report-body regression check. It does not mean the
validators are implemented in code, and it does not mean the report is the
final 100--200 page memoir.

## Nonclaims

This audit does not claim:

- final memoir completion;
- product readiness;
- implemented validator readiness;
- universal paper replication;
- final BGS truth.
