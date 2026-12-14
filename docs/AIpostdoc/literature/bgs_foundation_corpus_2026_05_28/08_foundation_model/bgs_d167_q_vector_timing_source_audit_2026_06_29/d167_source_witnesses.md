# D167 Source Witnesses

These lines establish the event-vector timing convention used by pydsge and D153/D163.

- `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py:76`: `pobs, q, l, k, flag = t_func_jit(`
- `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py:85`: `state[-dimq + dimeps :],`
- `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py:246`: `s = np.hstack((state, shocks))`
- `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py:250`: `l, k, flag = find_lk(bmat, bterm, x_bar, s)`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29/run/d153_b16_official_mask_obc_flag_localization.py:315`: `next_state, (l_val, k_val), flag = mod.t_func(pre_state, eps_t, return_k=True, linear=False)`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29/run/d153_b16_official_mask_obc_flag_localization.py:321`: `q = np.hstack((pre_state[-(mod.dimq - mod.dimeps) :], eps_t))`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/run/d163_binding_event_full_vector_export.py:234`: `next_state, (returned_l, returned_k), flag = mod.t_func(pre_state, eps_t, return_k=True, linear=False)`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/run/d163_binding_event_full_vector_export.py:239`: `q = np.hstack((pre_state[-(mod.dimq - mod.dimeps) :], eps_t))`

Interpretation:

pydsge `tools.t_func` passes the pre-transition state tail and current shock to `engine.t_func_jit`. `engine.t_func_jit` concatenates them into `s` and passes `s` to `find_lk`. D153/D163 construct the exported event vector using the same pre-state tail plus current masked shock convention.
