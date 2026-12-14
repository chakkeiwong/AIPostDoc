# Round 01 Claude Governance Review

Target class: `thesis_synthesis_governance_review`

Verdict: `REJECT`

Claude inspected the modified governance files and found that the new synthesis gate was mostly
present, but one hard anti-regression requirement was missing from the Phase 10 and Phase 10a
assembly/handoff layer.

## Required Patches

1. Patch Phase 10 final review so it explicitly rejects any candidate that does not preserve or
   explicitly supersede the best prior thesis substance.
2. Patch Phase 10a handoff so each affected chapter states whether the new material preserves or
   explicitly supersedes prior-best thesis substance.
3. Add schema fields:
   - `prior_best_artifact_path`
   - `best_prior_substance_preserved_or_superseded`
   - `supersession_rationale`
4. Add a hard veto for corpus integration that drops or thins prior-best chapter substance without
   chapter-specific preservation/supersession rationale.

## Claude Rationale

Claude accepted that the governance now blocks body-delta-only progress, v1-plus-governance prose,
weak target-class transfer, and non-integrated research artifacts. The remaining hole was
progress-by-replacement: a snapshot could integrate some new corpus findings while silently
regressing against the strongest prior thesis chapters.
