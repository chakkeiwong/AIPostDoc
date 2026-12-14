# D22 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D22 plan exists | PASS | `docs/plans/bgs_d22_branch_evidence_synthesis_candidate_decision_gate_plan_2026_06_18.md` |
| input manifest exists | PASS | `input_manifest.md` |
| synthesis script exists | PASS | `run/synthesize_d22_branch_board.py` |
| synthesis script syntax | PASS | `python3 -m py_compile synthesize_d22_branch_board.py` exited 0 |
| D19 input rows checked | PASS | script asserts 16 D19 path rows |
| D20 input rows checked | PASS | script asserts 8 D20 EQ8 pair rows |
| D21 input rows checked | PASS | script asserts 64 D21 path rows and effective Dynare exit 0 for all |
| branch evidence scorecard | PASS | `run/branch_evidence_scorecard.tsv` has 7 branch rows including L64-C boundary |
| candidate decision board | PASS | `run/candidate_decision_board.tsv` has all 8 finite candidates |
| next ladder candidate selection | PASS | 4 selected candidates and 4 reserve candidates |
| no new runtime | PASS | D22 generated synthesis tables only |
| nonclaims preserved | PASS | branch board, ladder contract, and close record preserve required no-claim list |

Verdict:

```text
LOCAL_CHECK_PASS_D22_BRANCH_EVIDENCE_SYNTHESIS_CANDIDATE_DECISION_GATE
```
