# No-Mod Foundation Certificate

Date: 2026-07-30
Status: `NO_STABLE_EXECUTABLE_FOUNDATION_YET`

## Claimed Target

The next numerical foundation must reproduce the published Maliar
consumption-saving Euler/AiO/constraint system before testing extensions, then
evaluate transfer on the DEQN analytical model and downstream relevance on
local SmallNK.

## Available Code

- The Maliar companion notebook is captured at SHA-256
  `810e7626ff3fad31f4cee6f9ee10e24fa11ece117d89d428d162b009054fd946`.
  It was written for Python 3.7.4-era TensorFlow and has not been executed in
  this corpus. Its objective swaps permanent and transitory shock arguments.
- DEQN analytical source is available from author repository commit
  `6b34fad66f3300a20bd97a715bd00428394d3ac1`, but the TensorFlow 1 code has not
  been executed locally.
- Local SmallNK code exists in `/home/chakwong/python/dsge_hmc`, but the shared
  checkout is heavily dirty and advanced concurrently during this documentary
  pass. It is not a stable Maliar-lane baseline. The required
  `canonical_small_nk_target`/`neural_aio_target` split exists only as a
  specification from an expired isolated snapshot.

## Why No Run Is Valid Now

Running any of these paths now would answer a different question from the one
declared:

- literal notebook execution could reproduce a known shock-order defect;
- DEQN execution would require a separate environment and compatibility plan;
- shared SmallNK execution would not bind a stable clean source tree or the
  required target split.

## What Unlocks Execution

1. A dedicated writable numerical worktree pinned to a reviewed commit.
2. A source-faithful Maliar adapter that corrects and tests the notebook shock order.
3. An independent residual/quadrature evaluator matching the paper's accuracy procedure.
4. A pinned DEQN analytical reference adapter or a justified no-execution comparison.
5. A SmallNK local-model specification that explicitly maps its reduction from
   Galí/Dynare and keeps canonical and neural-AiO residual targets separate.
6. A reviewed CPU smoke plan before any material training or GPU use.

This certificate does not say the code is unusable or the research direction
failed. It says that current code cannot support a source-faithful numerical
claim without a focused preparation step.
