# Packet Index And Evidence Drawer Coherence Review

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_packet_index_evidence_drawer_coherence_after_product_surface_2026-06-18.md
```

Verdict:

```text
PASS_AFTER_BOUNDED_COHERENCE_REPAIR_WITH_LIMITS
```

## Reader Finding

The CS17 product-surface migration made a real proposal improvement: PR-01, BP-01, HBP-01, and
HBP-02 now share one repository-local `run-fixture` / `validate` path. The proposal and packet index
mostly reflected this, but two phrases still pulled the reader backward.

The packet index still described the integrated product surface as if it were wholly future work.
The evidence-drawer walkthrough still said the "next proofs" were bad-paper ambiguity,
sign/convention messiness, and missing derivation or indexing gaps, even though the current
command-surface ladder now includes bounded rungs for those exact cases.

That is the kind of small inconsistency a skeptical reader can feel before they can name it. It
makes the proposal sound as if the evidence trail is being updated from several directions instead
of telling one clean story.

## Repair Applied

Patched the packet index section `What Is Not Strong Enough Yet` so the first missing proof now
distinguishes:

```text
repo-local run-fixture / validate surface exists
```

from:

```text
broader controller, stable run-directory lifecycle, user-facing command names, external-tool
adapters, and production-quality module boundaries remain future work
```

Patched the proposal evidence-drawer walkthrough so the earned limit says the first drawer began as
one protected transition, but the current evidence ladder now covers a grant-review fixture, a
bad-paper ambiguity fixture, a sign/convention fixture, and a missing-derivation/indexing fixture
through the same small command surface.

## Why This Matters

The repair does not add a new claim. It protects a claim already earned by CS13-CS17. The skeptical
reader should now see the intended distinction:

- this is no longer just a set of unrelated proof memos;
- it is still not a packaged product;
- the next real product questions are held-out benchmarks, broader controller packaging,
  external-tool overlap, PI usefulness, and longer supervision intervals.

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
56 passed in 0.18s
```

PDF build:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

Result:

```text
ai_junior_pi_full_proposal_v0.pdf built at 90 pages
```

PDF metadata:

```text
Pages: 90
File size: 576832 bytes
```

LaTeX log scan:

```text
no Warning/Error/Overfull/Underfull/undefined/Citation matches
```

Rendered-text checks confirmed:

```text
one repository-local command surface
The first version of this drawer proved one protected transition in one fixture. The current
evidence ladder is stronger
Broader controller and packaged product surface
```

Stale-phrase scan found no remaining stale future-tense claim that the integrated command surface
has not started. The phrase `one protected transition in one fixture` remains only inside the new
historical sentence and is intentional.

## Limits

No product capability, benchmark completion, implementation readiness, funding readiness, proposal
acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model, completed
derivation, BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML
authorization, external-tool execution, real-agent execution, blinded held-out benchmark, or
unsupervised-autonomy claim is made.

## Next Frontier

```text
BASELINE_AND_SKILL_PROMPT_COMPARATOR_EXECUTION_DESIGN_FOR_PROOF_LADDER
```

The next proposal-credibility gap is not another wording pass. The proposal now has a small command
surface. A skeptical reviewer will next ask how much of this is beaten by plain Codex/Claude, a
careful prompt, or a skill file. The next useful frontier is to design the comparator execution
package for PR-01/BP-01/HBP-01/HBP-02 without running external agents or model-file/runtime work
unless separately authorized.

