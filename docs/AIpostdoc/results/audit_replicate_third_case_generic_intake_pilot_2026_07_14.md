# Audit-Replicate Third-Case Generic Intake Pilot Result

Date: 2026-07-14

Verdict:
`THIRD_CASE_AGUIAR_GOPINATH_INTAKE_ACCEPTED_COMPLETED_PACKAGE_CORRECTLY_BLOCKED`

Milestone: `arc_milestone_09_third_case_generic_intake_pilot`

## Outcome

Aguiar and Gopinath (2007) is selected as the third development case. Its
small-open-economy stochastic-trend mechanism, structural GMM identification,
and analytical-versus-simulated moment mismatch are materially different from
Hansen and Born-Pfeifer.

The paper, metadata, and one third-party Dynare reconstruction are durably
captured and hash-bound. Sections III-V, Tables 3-5, and the data/Solow-residual
Appendix received an intake-level technical reading. Static source/code
alignment supports the normalized core model with important limits: the code
is not author code, changes theoretical moments to a simulated approximation,
does not implement GMM or the empirical validation blocks, and references a
historical `agmodel.mod` that was not recovered in bounded search.

Three real common roles were normalized:

- `corpus_manifest`;
- `technical_reading`; and
- `source_code_alignment`.

The completed-package controller correctly rejected promotion because
`package_readme`, `package_verifier`, `reader_readback`, and `report_pdf` do not
yet exist. No placeholders were created, no target-specific controller branch
was added, no reviewed-package transition or close was emitted, and no model
was executed.

## Skeptical Audit Repair

The original plan language required a controller request that validates. That
was materially wrong for an intake-only phase because milestone 08's adapter is
a completed reviewed-package contract. Forcing acceptance would have required
fabricated downstream roles or weakening the adapter. The plan was visibly
repaired before the controller check: honest intake now passes when the three
real roles normalize and the unchanged controller rejects their promotion for
the four named missing roles.

## Evidence Contract Result

| Contract item | Result |
| --- | --- |
| Question | Answered for intake: a fresh paper/source object can be normalized without paper-specific generic-core logic, while incomplete package promotion fails closed. |
| Exact baseline | Milestone 08 completed Born-Pfeifer reviewed-package replay. |
| Primary criterion | PASS after skeptical repair: selected target, durable corpus, identity record, technical reading, honest role map, and exact negative-control rejection. |
| Vetoes | PASS: no duplicate mechanism, code-oracle claim, placeholder evidence, held-out relabeling, target branch, or model runtime. |
| Explanatory only | Source/file counts and repository freshness were not used as promotion evidence. |
| Not concluded | Scientific reconstruction, GMM replication, runtime feasibility, exact replication, universal capability, portability, or product readiness. |

## Candidate Decision

| Candidate | Disposition | Reason |
| --- | --- | --- |
| Aguiar-Gopinath (2007) | selected | smallest case adding open-economy stochastic growth, estimation, and a real paper/code method mismatch |
| Garcia-Cicco et al. (2010) | deferred | scientifically useful but data and estimation burden would confound intake |
| Basu-Bundick (2017) | deferred | nonlinear GIRF/runtime conventions would dominate an intake-only test |

## Source And Code Identity

- Paper SHA-256:
  `ddd00c11e7ae0ab60d5a9bbee0b6092b2df53d0e76a406343e1816148b33d21d`.
- Pinned `.mod` SHA-256:
  `4e16b74227230481b6fe92715d8555c919962cf97bdb9ede4aa55dea4aec7d07`.
- Git commit: `b5e36c09cc7058a92cf9efea0b929716e4922971`.
- Git blob: `75bd68610f7c49b7e9e67801de450d80b58bac0d`.
- PDF byte warning: local 236,227-byte MD5
  `bf46b25d279a1a884cda2b85f8ed8f47` differs from DASH metadata's
  218,121-byte MD5 `06e806710fa283df88f1246d498e2ee2`.
- Historical `agmodel.mod`: not recovered; absence is not claimed.

## Negative Control

The actual local command was:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m dynaremcp.cli \
  audit-replicate reviewed-evidence-replay \
  --paper-id aguiar_gopinath_2007 \
  --title 'Emerging Market Business Cycles: The Cycle Is the Trend' \
  --evidence-root docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14 \
  --package-manifest docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/09_reviews/generic_intake_negative_control/intake_manifest.json \
  --package-validation docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/09_reviews/generic_intake_negative_control/intake_validation.json \
  --out /tmp/dynaremcp_arc09_aguiar_gopinath_intake_negative_v1
```

It exited `1` with exactly:

```text
reviewed_evidence_manifest_missing_roles:package_readme,package_verifier,reader_readback,report_pdf
```

The adapter emitted one explicitly non-authoritative receipt. Reviewed-package
transition count was zero, and reviewed-package close, close manifest, and
report claims remained absent. The ordinary generic intake scaffold did close
its separate local identity/scope node; that control-plane transition is not a
reviewed-package or scientific transition.

The first attempted CLI invocation lacked `PYTHONPATH=src`, failed before
import with `ModuleNotFoundError`, and created no output. It is classified as an
environment entrypoint mismatch, not controller or scientific evidence.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `850ded4d82ebfd95b8a0bf18b184dd88c703f1dc` |
| Command | exact negative-control command above |
| Environment | repository source via `PYTHONPATH=src`; Python 3.11.15; x86_64 |
| CPU/GPU | local metadata/controller work only; no model or numerical framework initialized; adapter subprocess hides GPU |
| Data version | paper/code hashes above; no empirical data executed |
| Random seeds | N/A, no stochastic or model execution |
| Wall time | 0.3 seconds for controller-reaching attempt |
| Output | `/tmp/dynaremcp_arc09_aguiar_gopinath_intake_negative_v1` plus durable negative-control result in corpus |
| Plan | `docs/plans/audit_replicate_third_case_generic_intake_pilot_2026_07_14.md` |
| Result | this file |

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept milestone-09 intake with limits | pass after contract repair | all intake vetoes clear; incomplete package rejected exactly | historical code comparator and target-specific numerical method remain unresolved | depth-one source closure, recover/block `agmodel.mod`, and freeze a runtime evidence contract | scientific or exact replication, runtime feasibility, product readiness |

## Three Evidence Ledgers

- Engineering: generic core had zero target-name scan matches; controller
  rejected the incomplete package; package transitions and close stayed absent.
- Numerical: not assessed; no retrieved code, Dynare, Octave, data, or model
  process ran.
- Scientific: source reading supports the trend-versus-transitory mechanism and
  identifies a defensible Table 5 overlap, but all reported results remain
  paper claims.

## Post-Run Red Team

The strongest alternative explanation is that the selected case appears
tractable only because the available third-party file omits the paper's GMM,
data, and empirical-validation pipeline. A later source audit or analytical
comparator could show that Table 5 is not a meaningful same-object target. That
would overturn the proposed runtime branch but not the milestone-09 intake
finding that the controller represented the evidence boundary honestly.

## Next Frontier

Proceed to source closure and runtime-contract design only. Retrieve and inspect
the method sources needed for the selected target, continue the historical
`agmodel.mod` search, distinguish fitted from non-fitted Table 5 cells, and
freeze analytical-versus-simulated baselines, seeds, uncertainty, filters, and
vetoes. Running the `.mod` remains a separate Tier C action.

