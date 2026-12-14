# D47 Local Check Record

Date: 2026-06-19

| check | result |
| --- | --- |
| runner syntax check | PASS: `python3 -m py_compile .../run/d47_matched_l68_comparator.py` |
| bounded runner | PASS: `timeout 1800 conda run -n bgs-pydsge-py38 python .../run/d47_matched_l68_comparator.py` exited 0 |
| result JSON parse | PASS: `python3 -m json.tool .../run/d47_matched_l68_comparator_result.json` |
| D47 contract pass | PASS: `contract_pass = true` |
| backend summary present | PASS: `run/d47_branch_backend_summary.tsv` |
| common-start table present | PASS: 108 accepted rows plus header |
| rejected-start table present | PASS: 25 rejected rows plus header |
| source YAML/data unchanged | PASS |
| D47 worker still running | PASS: no persistent D47 comparator worker after completion |

## Notes

The syntax check created a local Python bytecode cache under the D47 run
directory. It is not evidence for the scientific result and should be ignored
or removed in a later housekeeping pass if desired.
