# D82 Local Check Record

Date: 2026-06-23

Checks run:

```text
python3 -m py_compile run/d82_two_candidate_build_and_diagnostics.py
python3 run/d82_two_candidate_build_and_diagnostics.py
python3 -m py_compile run/d82_zero_warm_replay_probe.py
python3 run/d82_zero_warm_replay_probe.py
pandoc final_report_d82.md -o rendered/final_report_d82.pdf --pdf-engine=xelatex --toc --metadata title="BGS D82 Lambda_CBL Two-Candidate Comparison"
```

Runtime result:

```text
D82_CODE_MODE_COVARIANCE_GATE_BLOCKED
```

PDF result:

```text
PASS: rendered/final_report_d82.pdf
```
