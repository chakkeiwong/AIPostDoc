# CS76 Phase 03 Claude Review Prompt Round 02

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

This is a focused review of the held-out design R1 repair.

Round 01 found:

- schema separation was strong;
- scorer-freeze and anti-overclaiming structure was strong;
- missing explicit origin provenance;
- missing explicit rule that held-out packets are not relabeled visible seed fixtures;
- missing explicit rule that sealed answers are not derived from Phase 02/05 scored outputs;
- missing invalidation rules for answer-key exposure, post-freeze scorer mutation, provenance failure, or packet/key
  hash mismatch.

Applied repairs:

- Added `Origin Provenance Rules` requiring packet author/generator, creation date, source inputs, seed fixture
  consultation status, Phase 02/05 scored-output consultation status, packet hash, sealed answer-key hash, scorer
  version/hash, answer-key custody location, and leakage reviewer.
- Added rule: held-out packets may be inspired by public taxonomy but must not be relabeled seed fixtures.
- Added rule: sealed answers must be authored before outputs are inspected and must not be synthesized from Phase
  02 or Phase 05 scored outputs.
- Added `heldout_status_void_not_a_heldout_result` invalidation rules for answer-key exposure, exact public answer
  fields, relabeled seed fixtures, Phase 02/05-derived sealed answers, post-output scorer/label changes, hash
  mismatch, missing custody record, or product-runtime substitution without approval.
- JSON template now includes required origin-provenance fields and held-out status invalidation rules.
- Mechanical validation and full benchmark self-tests pass.

Question:

Are the Round 01 held-out design blockers sufficiently fixed to close Phase 03 as design-only, not execution or
performance?

Findings first. End with exactly:

VERDICT: AGREE

or

VERDICT: REVISE
