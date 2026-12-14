# Fresh Small-Paper Pilot Authorization Packet

Date: 2026-07-08

Lane:

```text
audit_replicate_controller
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Purpose

The BGS replay proved that the controller can organize a known, already
completed forensic trace. The next scientific-engineering question is harder:
can the same controller handle a fresh, smaller paper without falling back into
the old stop-go pattern?

This packet prepares that launch. It does not launch it.

## Target Selection Rule

Choose a small paper or replication package that is useful precisely because it
is not BGS:

- public paper or stable access record;
- public code/data, or an honest no-run route;
- small enough that a first pilot can finish with a readable report;
- has a clear model, method, table, figure, or executable object;
- has a foundation spine that can be named without a long historical dig;
- does not require private credentials, author emails, or paywalled material.

The target should be selected by screening candidate papers against:

```text
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_candidate_criteria_2026_07_08.json
```

## Protected Actions Required For The Later Pilot

A real fresh pilot will likely need some protected actions. They are not
authorized by this packet. They are named so the next authorization can be
specific.

### Public Retrieval

Protected action:

```text
bounded_public_retrieval
```

Likely needed for paper PDFs, official repositories, replication packages,
readmes, small code files, data descriptors, DOI/arXiv/RePEc/Zenodo/OSF pages,
and errata pages.

Boundary: bounded public retrieval only. No private credentials, no author
emails, no paywalled access, no broad clone if small raw files or stable access
records suffice.

### Runtime

Protected actions:

```text
run_dynare_runtime
run_pydsge_runtime
```

These are only needed if the selected pilot has a Dynare or pydsge-like
surface. Runtime must be bounded: compile, smoke, short deterministic
simulation, short likelihood check, or clearly scoped no-run certificate.

Boundary: no broad posterior/MCMC, no long sampler, no model-file edits, and no
claim of scientific truth from a smoke test.

### MCMC Or Posterior

Protected action:

```text
run_broad_mcmc
```

Default status: not authorized for the first pilot launch. If a target requires
posterior evidence, the pilot should first write a posterior authorization
subpacket with budget, diagnostics, seeds, convergence criteria, and nonclaims.

### Source Edits

Protected actions:

```text
edit_source_yaml
edit_source_data
edit_source_model
```

Default status: not authorized. The pilot should prefer package-local copies,
patch files, or generated variants. Any source edit requires a separate
authorization with a rollback and provenance plan.

### Publication And Final Claims

Protected actions:

```text
publication_or_committee_submission
final_scientific_truth_claim
product_readiness_claim
```

Default status: not authorized. The pilot may produce a report and code
package, but cannot claim product readiness, universal replication capability,
or final scientific truth.

## Evidence Contract For The Later Pilot

| Field | Contract |
| --- | --- |
| Question | Can the controller produce an exact, partial, or best-available reconstruction package for a fresh small paper? |
| Baseline | BGS replay/backtest controller substrate, not BGS scientific content. |
| Comparator | Manual small-paper replication discipline: source corpus, foundation, code/data inventory, executable/no-run gate, figure/table route, report/readback. |
| Primary pass criterion | A fresh pilot run directory reaches final report/code/no-run close with exact/partial/best-reconstruction/true-blocker labels. |
| Veto diagnostics | Foundation skipped, code/data skipped without certificate, protected action crossed without authorization, report is governance-only, exact replication claimed without same-object evidence. |
| Explanatory diagnostics | Corpus count, equation count, code inventory, smoke result, figure/table similarity, review notes, runtime logs. |
| Not concluded | Product readiness, universal replication, scientific truth, publication acceptance, or permission for broad MCMC. |

## No-Run Fallback

If no suitable pilot target can be launched under bounded public evidence and
runtime limits, the controller should write a no-run certificate rather than
pretend progress.

The certificate must state:

- target considered;
- public source route attempted or unavailable;
- code/data route status;
- foundation route status;
- exact protected action that blocks launch;
- best local reconstruction still possible;
- what evidence or authorization would unblock the pilot;
- nonclaims.

Template:

```text
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_no_run_certificate_template_2026_07_08.md
```

## Proposed Next Authorization Text

If the senior PI wants to launch the pilot, the useful authorization would be:

```text
I authorize a bounded fresh small-paper audit-replicate pilot under the visible
gated execution protocol.

Allowed:
- bounded public retrieval for candidate screening and selected pilot source
  capture;
- local durable corpus creation;
- bounded code/data inspection;
- bounded compile/smoke/short deterministic runtime only when the selected
  target has public code and the run plan states the exact command;
- package-local generated variants and no-run certificates;
- final pilot report and code/no-run package.

Forbidden:
- private credentials, author emails, paywalled access, or broad downloads;
- source YAML/data/model edits;
- broad MCMC/posterior sampling;
- publication, committee submission, product-readiness claim, universal
  replication claim, or final scientific-truth claim.

Stop only when:
- the selected pilot closes with exact/partial/best-reconstruction/true-blocker
  report and code/no-run package; or
- all screened candidates hit true blockers; or
- a protected boundary not covered above is reached.
```

## Current Verdict

```text
PILOT_READY_FOR_EXPLICIT_AUTHORIZATION_PACKET_REVIEW_NOT_LAUNCHED
```

The packet is ready to support a later launch decision. It is not a pilot run,
not fresh scientific evidence, and not product readiness.
