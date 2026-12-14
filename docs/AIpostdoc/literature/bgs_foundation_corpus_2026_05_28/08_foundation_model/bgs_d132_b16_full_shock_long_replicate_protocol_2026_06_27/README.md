# BGS D132 B16 Full/Shock Long-Replicate Protocol

This package tests the D115-B16 full/shock candidate under the repaired D117
diagnostic contract and a D125-style long-replicate protocol.

It is package-local diagnostic evidence only. It does not edit source YAML,
data, or model files, and it does not claim active `lamb_cbl` repair, full BGS
truth, shock extraction, counterfactual readiness, or posterior convergence.

Interim close/readout files may exist while the second independent 12288-step
replicate is still running. Those files are authoritative only when
`d132_phase_close_record.md` says `close_status = phase_close`; otherwise the
live frontier is to wait for and evaluate the merged two-replicate result.
