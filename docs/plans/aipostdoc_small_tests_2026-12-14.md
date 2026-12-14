# Small tests of research judgment

14 December 2026 · Development checks based on `f0ec5422`

Can we catch a wrong decision or a cosmetic edit before asking someone to review a long report? Start with three pairs because they isolate three distinct mistakes in local projects. For each pair change one input and keep the question fixed. Compare an answer with the stated evidence and a separately specified key. Compare the proposal packet against the actual edit. A heading change and a correction must be distinguishable when the run reopens. Neither an applied edit nor a request for release proves the claim was resolved.

Preflight passed. The source revisions and table rows were checked. Use local, self-contained examples to avoid changes to neighboring projects or dependencies on their environments. A fixed verdict can appear correct on one prompt, so test both directions. Incomplete answers, the wrong decision or quantity, a false claim of repair, lost context and changed inputs fail the relevant check. Explicitly test wrong and missing responses. A reader must still check that the paragraph uses the evidence faithfully, explains its limits and suggests an informative next check. Test totals and elapsed time are descriptive.

Run `CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q tests/small` in AIPostDoc. Reproduce the packet defect before making a local correction. Check adjacent proposal runtime tests and the optional answer-file path. Stop after the three pairs, negative controls and focused regression checks. Use pytest temporary directories for each run. No network, paid calls, GPU work, held-out tasks or changes to the survey. These are engineering checks with examples, without a claim about live agent performance, reader acceptance or generalization.

## Results and restart

Python 3.13.13 on CPU with GPU devices hidden. The first test adapter used an uppercase attempt ID as an action ID. Switching to the supported lowercase action names exposed the actual problem. The heading-only control kept the original claim while the PI packet reported a repair. The packet now lists each applied replacement and reports that the objection remains unverified. Permission to release is unchanged.

| Check | Observed result |
| --- | --- |
| Quick command above | 7 passed in 5.49 seconds with supplied examples. |
| Same command with `AIPOSTDOC_ANSWERS` set | A complete file passed. Copying the supported answer across each pair failed exactly three cases. Removing a record identified the missing ID. |
| `CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q tests/test_ai_junior_pi_product_runtime.py tests/test_ai_junior_pi_codex_worker.py` | 23 passed, including crash recovery, blocked edits and detection of a missing edit history. |
| Reopen a run made by the original runtime at `f0ec5422` | The first patch rejected the earlier packet. The compatibility fix validated the original state, returned the new wording and left the stored packet byte-identical. |

Use the [questions and reading guide](../../tests/small/README.md) for a fresh response. The next question is whether the assistant finds the error when the prompt no longer singles out the disputed claim. The development examples cannot answer that question.
