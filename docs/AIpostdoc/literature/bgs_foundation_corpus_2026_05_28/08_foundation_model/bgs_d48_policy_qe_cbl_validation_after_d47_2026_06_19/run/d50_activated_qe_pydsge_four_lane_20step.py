#!/usr/bin/env python3
"""D50 four-lane activated QE pydsge 20-step mechanics wrapper."""

from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
BASE_PATH = RUN_DIR / "d48b_activated_qe_pydsge_bounded_runtime.py"


def load_base():
    spec = importlib.util.spec_from_file_location("d48b_runtime_base", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load base runner from {BASE_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d48b_runtime_base"] = module
    spec.loader.exec_module(module)
    return module


def main() -> None:
    base = load_base()
    base.NSTEPS = 20
    base.RESULT_PATH = base.RUN_DIR / "d50_activated_qe_pydsge_four_lane_20step_result.json"
    base.COMMON_START_TABLE_PATH = base.RUN_DIR / "d50_common_finite_start_table.tsv"
    base.REJECTED_START_TABLE_PATH = base.RUN_DIR / "d50_rejected_start_table.tsv"
    base.BACKEND_SUMMARY_PATH = base.RUN_DIR / "d50_branch_backend_summary.tsv"
    base.SOURCE_AUDIT_PATH = base.PKG_DIR / "d50_source_copy_hash_audit.tsv"
    base.VARIANT_DIFF_PATH = base.PKG_DIR / "d50_declared_variant_diffs.md"
    base.COMPAT_PATH = base.RUN_DIR / "d50_compatibility_shim_report.tsv"
    base.COMPAT_ROWS = []
    original_ensure_local_inputs = base.ensure_local_inputs

    def ensure_local_inputs():
        audit = original_ensure_local_inputs()
        text = base.VARIANT_DIFF_PATH.read_text(encoding="utf-8")
        base.VARIANT_DIFF_PATH.write_text(
            text.replace("D48-B Declared", "D50 Declared", 1),
            encoding="utf-8",
        )
        return audit

    base.ensure_local_inputs = ensure_local_inputs

    def run_branch_mcmc(branch_id: str, mod, starts):
        import emcee
        import emcwrap as ew

        base.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        backend_path = base.OUTPUT_DIR / f"d50_{branch_id}_20step_sampler.h5"
        if backend_path.exists():
            backend_path.unlink()
        moves = ew.DIMEMove(aimh_prob=0.1, live_dangerously=True)
        mod.path = str(base.OUTPUT_DIR)
        mod.name = f"d50_{branch_id}_20step"
        mod.description = "D50 four-lane activated-QE 20-step mechanics pilot only"
        started = time.time()
        mod.mcmc(
            starts,
            moves=moves,
            nsteps=base.NSTEPS,
            tune=1,
            backend=str(backend_path),
            update_freq=False,
            verbose=False,
            debug=False,
            skip_initial_state_check=True,
        )
        seconds = time.time() - started
        backend = emcee.backends.HDFBackend(str(backend_path), read_only=True)
        chain = backend.get_chain()
        log_prob_arr = backend.get_log_prob()
        accepted = base.read_accepted_from_hdf(backend_path)
        return base.summarize_backend(branch_id, backend_path, chain, log_prob_arr, accepted, seconds)

    base.run_branch_mcmc = run_branch_mcmc
    base.main()


if __name__ == "__main__":
    main()
