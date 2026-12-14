# D429 Phase 01 Result: Code Evidence Freeze

Date: 2026-07-05 HKT

## Verdict

```text
D429_PHASE01_CODE_EVIDENCE_FREEZE_PASS_WITH_TRACKING_ACTIONS_OPEN
```

Phase 01 froze the claim-critical code, data, mode, sampler, published-results,
official-source, and current-report witnesses needed before any final-surface
or runtime upgrade work.

## Evidence Contract Check

| Field | Status |
| --- | --- |
| Question answered | yes: the current claim-critical code and result witnesses are named |
| Baseline/comparator | D378 code index, D428 restricted report, D285/D296/D386/D266/D270/D288 evidence |
| Primary criterion | pass with caveat: key artifacts have paths, hashes, roles, rerun routes, claim boundaries, and tracking decisions |
| Veto diagnostics | no source edit was disguised as a package-local variant; no final code correctness was claimed |
| Nonclaims preserved | no final surface, no code correctness beyond inventory, no runtime, no posterior convergence |

## Artifacts Written

- `d429_phase01_code_package_inventory.tsv`
- `d429_phase01_rerun_command_ledger.md`
- `d429_phase01_git_tracking_decision.tsv`
- `d429_phase01_tracking_quarantine_certificate.md`
- `d429_phase01_result.md`

## Main Findings

The restricted active-lambda bridge has a concrete package-local pydsge/Dynare
witness set:

- pydsge YAML copy;
- Dynare `.mod` copy;
- data copy;
- mode point;
- bridge script;
- likelihood and parameter-order outputs.

The synthetic and posterior upgrade evidence is not equally durable yet:

- D296 same-surface synthetic validation exists and has hashes, but the D296
  directory is untracked.
- D386 ridge-spread bounded posterior diagnostic exists and has hashes, but the
  D386 directory is untracked.
- D288 full-draw Figure 4--5 evidence is tracked but currently modified in the
  working tree.
- The current report TeX/PDF/text extract are tracked but currently modified in
  the working tree.

This means D429 can safely proceed to Phase 02 as source/code inspection only
after applying the tracking quarantine certificate. Final-surface authority may
not rely on D296/D386/D429 or the modified D288/report files without a later
explicit tracking/diff-review step.

## Local Checks Actually Run

- `sha256sum` over the curated claim-critical artifact set.
- `git ls-files` check over D285/D296/D386/D266/D270/D288/report/official-PDF
  families.
- `git status --short` inspection.
- Phase 01 no-overclaim check by construction: this phase performed no runtime
  and made no code-correctness or final-BGS claim.

## Claude / Codex Review Status

Claude review remains unavailable for this gate. A second tiny probe was run:

```text
timeout 120 bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name bgs-d429-probe-r2 --model opus --effort low 'Reply exactly: OK'
```

It returned no `OK` before timeout. Status:

```text
CLAUDE_PROBE_TIMEOUT_R2
```

Therefore Phase 01 uses the documented Codex hostile fallback review path. A
fresh Codex-agent review should inspect this result and Phase 02 before Phase
02 is treated as reviewed.

## Fallback Review Repair

Fresh Codex hostile review returned `VERDICT: REVISE` with one material
concern: the Phase 02 handoff needed a stronger fence against hidden reliance
on untracked D296/D386 artifacts and modified D288/report artifacts.

Repair applied:

- wrote `d429_phase01_tracking_quarantine_certificate.md`;
- patched Phase 02 entry conditions and evidence contract to require the
  frozen candidate set and quarantine rule.

## Phase 02 Handoff

Phase 02 may start as source/code inspection. It must decide whether the final
target surface is:

1. restricted active-lambda paper-shadow only;
2. full active-CBL/full-54;
3. total-CBL/liquidity coefficient reparameterization;
4. no-CBL or alternative robustness surface;
5. or a blocker-certified surface frontier.

Phase 02 must not select a surface merely because it runs. It must map every
candidate to source/code witnesses and record why candidates are accepted,
rejected, or deferred.

No runtime, source edit, model-file edit, posterior/MCMC, publication, or final
BGS claim is authorized by Phase 01.
