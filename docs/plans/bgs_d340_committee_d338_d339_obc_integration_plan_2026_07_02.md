# BGS D340 Committee D338-D339 OBC Integration Plan

Date: 2026-07-02

## Phase Objective

Integrate D338 and D339 into the committee-facing monograph so the OBC
boundary no longer overstates the old initial-state/shock-unit ambiguity.

D338 accepted the same-object input contract: the D286 pydsge initial state is
mapped into Dynare declaration order, the injected vector is in the correct
place before `occbin.solver`, and pydsge residual values match the Dynare
surprise-shock block without detected scaling. D339 then used that contract
and still rejected full-path approximation promotion. The report should say
that, in human-readable prose.

## Evidence Contract

Question: Does the committee monograph reflect the D338-D339 OBC boundary?

Baseline/comparator: current D337 PDF/text, D338 gate, and D339 gate.

Primary criterion:

- old wording that says the next step is to map initial state and audit shock
  units is replaced or qualified;
- report states D338 accepted the same-object input contract;
- report states D339 rejected h185 full-path approximation promotion with the
  key numbers: h101/h102 pass local thresholds, h185 common max about 166.41,
  headline max about 22.44, headline path-scale ratio about 2.11 versus the
  five-percent rule, binding spell from period 112, and stronger pydsge
  exactness veto from D336;
- PDF rebuild succeeds and rendered text contains the new wording.

Veto diagnostics:

- PDF build fails;
- rendered text still presents initial-state/shock-unit mapping as the next
  unresolved OBC frontier without mentioning D338/D339;
- report claims final BGS replication, exact OBC validation, or paper error.

Nonclaims:

- no final BGS replication;
- no exact full-path OBC validation;
- no accepted full-path approximation;
- no paper-error accusation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: integrates D338/D339 after D337, not stale D318/D336 wording alone. |
| proxy promotion | PASS: D338 mapping pass is not promoted to OBC validation; D339 full-path failure remains the verdict. |
| hidden assumption | PASS: D339 ratio denominator is described as same-variable pydsge path scale, not a published effect-size denominator. |
| stale context | PASS: D339 is the newest OBC gate and supersedes old "next step must map" wording. |
| artifact irrelevance | PASS: rebuilt PDF and text extraction are the relevant committee-facing artifacts. |
| missing stop condition | PASS: stop after TeX patch, PDF rebuild, rendered-text verification, and phase result. |

Audit verdict:

```text
D340_PLAN_AUDIT_PASS_COMMITTEE_D338_D339_OBC_INTEGRATION
```

## Command

```bash
latexmk -pdf -interaction=nonstopmode bgs_human_derivation_monograph_d176.tex
pdftotext bgs_human_derivation_monograph_d176.pdf bgs_human_derivation_monograph_d176_pdf_text.txt
```

Run from:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/
```

## Stop Conditions

- Stop if the TeX patch would require changing scientific claims outside the
  OBC boundary.
- Stop after the PDF and rendered text are updated and verified.
