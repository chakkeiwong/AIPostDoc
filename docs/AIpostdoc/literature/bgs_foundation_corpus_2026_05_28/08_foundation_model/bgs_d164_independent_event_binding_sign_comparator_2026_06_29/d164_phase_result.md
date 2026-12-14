# D164 Phase Result

Verdict: `D164_INDEPENDENT_EVENT_BINDING_SIGN_COMPARATOR_FAILED_OR_MIXED`

D164 independently recomputed the event-level OBC sign conditions over the D163 full-vector payload using NumPy logic rather than pydsge's regime-selector loop.

Self-check:
- events checked: `74`
- max margin vector error vs D163: `4.809088786617118e+234`
- all binding signs match D163: `True`
- all five-family margin vectors match D163: `False`
- events with exact candidates: `0`
- self-check pass: `False`

Artifacts:
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d164_independent_event_binding_sign_comparator_2026_06_29/run/d164_independent_event_binding_comparison.tsv`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d164_independent_event_binding_sign_comparator_2026_06_29/run/d164_independent_event_binding_comparator_selfcheck.json`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d164_independent_event_binding_sign_comparator_2026_06_29/d164_next_full_path_comparator_gate.md`

Nonclaims:
- no exact-OBC counterfactual validation
- no full Dynare/OccBin comparator yet
- no final committee-ready report
