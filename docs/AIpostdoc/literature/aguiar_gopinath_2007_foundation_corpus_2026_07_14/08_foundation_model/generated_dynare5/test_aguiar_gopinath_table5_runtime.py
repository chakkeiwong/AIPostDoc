#!/usr/bin/env python3
"""No-model tests for the Aguiar-Gopinath Table 5 generated harness."""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys

import pytest


MODULE_PATH = Path(__file__).with_name("aguiar_gopinath_table5_runtime.py")
SPEC = importlib.util.spec_from_file_location("aguiar_gopinath_table5_runtime", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load Aguiar-Gopinath harness")
AG = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = AG
SPEC.loader.exec_module(AG)


def good_payload(case: object) -> dict[str, object]:
    return {
        "case_id": case.case_id,
        "branch": case.branch,
        "observed_seed": case.seed,
        "observed_beta": case.beta,
        "country": "mexico",
        "periods": AG.PERIODS,
        "hp_lambda": AG.HP_LAMBDA,
        "cyclical_shape": [AG.PERIODS, 4],
        "moments": dict(AG.PAPER_TARGETS),
        "steady_state_finite": True,
        "max_abs_static_residual": 1e-10,
        "solve_tolf": 1e-5,
        "determinacy_result": 1,
        "unstable_eigenvalue_count": 4,
        "forward_variable_count": 4,
        "process_returncode": 0,
    }


def test_import_and_source_verification_have_no_subprocess(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fail(*args: object, **kwargs: object) -> None:
        raise AssertionError("static verification must not start subprocesses")

    monkeypatch.setattr(AG.subprocess, "run", fail)
    assert AG.verify_sources()["retrieved_original_immutable"] is True
    assert AG.validate_case_graph()["accepted"] is True


def test_frozen_case_graph_is_exact_and_paired() -> None:
    graph = AG.validate_case_graph()
    assert graph["accepted"]
    assert graph["all_case_count"] == 20
    assert graph["preflight_case_count"] == 2
    assert graph["remaining_case_count"] == 18
    assert {case.branch for case in AG.preflight_cases()} == set(AG.BRANCH_BETAS)
    assert {case.seed for case in AG.preflight_cases()} == {2026071401}


@pytest.mark.parametrize("case", AG.all_cases())
def test_generated_models_pass_allowlist(case: object) -> None:
    generated, record = AG.generate_model_text(case)
    validation = AG.validate_generated_text(case, generated)
    assert validation["accepted"]
    assert record["allowed_changes"] == [
        "select frozen beta branch",
        "remove Figure 3 and plotting work",
        "inject Octave RNG states immediately before Table 5 simulation",
        "normalize Dynare 5 Octave workspace rows to columns",
        "retain source Table 5 transformations and export structured evidence",
    ]
    assert generated.count("stoch_simul(") == 1
    assert "periods=100000" in generated
    assert "sample_hp_filter" in generated
    assert validation["octave_orientation_normalized"]
    assert "g = g(:);" not in generated
    assert "phase_ag07_g = transpose(g);" in generated


def test_source_original_is_unchanged_after_generation() -> None:
    before = AG.sha256_file(AG.SOURCE_MODEL)
    for case in AG.all_cases():
        AG.generate_model_text(case)
    assert AG.sha256_file(AG.SOURCE_MODEL) == before == AG.SOURCE_SHA256


def test_static_builder_creates_20_validated_preprocessed_copies(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls: list[list[str]] = []

    def pass_preprocessor(*args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        command = list(args[0])
        calls.append(command)
        assert command[0] == str(AG.DYNARE_PREPROCESSOR)
        return subprocess.CompletedProcess(command, 0, stdout="accepted", stderr="")

    monkeypatch.setattr(AG.subprocess, "run", pass_preprocessor)
    output = tmp_path / "static"
    result = AG.build_static_artifacts(output)
    assert result["validation"]["accepted"]
    assert result["validation"]["generated_case_count"] == 20
    assert result["validation"]["all_generated_preprocessor_checks_pass"]
    assert len(calls) == 20
    manifest = json.loads((output / "static_manifest.json").read_text())
    assert manifest["status"] == "static_generated_copies_validated_no_model_execution"
    assert len(manifest["generated_records"]) == 20


def test_generated_preflight_copy_passes_installed_dynare_preprocessor(
    tmp_path: Path,
) -> None:
    case = AG.preflight_cases()[0]
    case_dir = tmp_path / case.case_id
    case_dir.mkdir()
    generated, _ = AG.generate_model_text(case)
    (case_dir / AG.MODEL_FILENAME).write_text(generated, encoding="utf-8")
    result = AG.validate_generated_preprocessor(case_dir)
    assert result["accepted"], (case_dir / "dynare_preprocessor_stdout.log").read_text()
    assert result["no_octave_or_model_execution"] is True


def test_runtime_is_disarmed_without_explicit_flag(tmp_path: Path) -> None:
    with pytest.raises(PermissionError):
        AG.run_authorized_full(tmp_path / "full", False)


def test_runtime_requires_cpu_hiding(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CUDA_VISIBLE_DEVICES", raising=False)
    with pytest.raises(RuntimeError, match="CUDA_VISIBLE_DEVICES=-1"):
        AG.run_authorized_full(tmp_path / "full", True)


def test_runtime_payload_accepts_complete_valid_case() -> None:
    case = AG.Case("paper_beta_0p98", 2026071401)
    assert AG.validate_runtime_payload(case, good_payload(case))["accepted"]


@pytest.mark.parametrize(
    ("field", "value", "check"),
    [
        ("observed_seed", 1, "seed_match"),
        ("observed_beta", 0.5, "beta_match"),
        ("country", "canada", "country_match"),
        ("periods", 99, "periods_match"),
        ("max_abs_static_residual", 1e-3, "static_residual_pass"),
        ("determinacy_result", 0, "determinacy_pass"),
        ("process_returncode", 1, "process_returncode_zero"),
    ],
)
def test_runtime_payload_vetoes_identity_and_numerics(
    field: str, value: object, check: str
) -> None:
    case = AG.Case("paper_beta_0p98", 2026071401)
    payload = good_payload(case)
    payload[field] = value
    validation = AG.validate_runtime_payload(case, payload)
    assert validation[check] is False
    assert validation["accepted"] is False


def test_summary_statistics_and_compatibility_labels() -> None:
    inside = AG.summarize_values([2.4] * 10)
    assert AG.compatibility_label(inside, 2.4) == "compatible"
    outside = AG.summarize_values([2.5] * 10)
    assert AG.compatibility_label(outside, 2.4) == "discrepant"
    mixed = AG.summarize_values([2.39, 2.41] * 5)
    assert AG.compatibility_label(mixed, 2.4) == "monte_carlo_inconclusive"


def test_full_summary_requires_all_twenty_payloads() -> None:
    case = AG.Case("paper_beta_0p98", 2026071401)
    with pytest.raises(ValueError, match="inventory"):
        AG.summarize_runtime({case.case_id: good_payload(case)})


def test_full_summary_preserves_fitted_diagnostic_boundary() -> None:
    payloads = {case.case_id: good_payload(case) for case in AG.all_cases()}
    result = AG.summarize_runtime(payloads)
    rows = result["classification_rows"]
    assert len(rows) == 20
    assert sum(row["role"] == "fitted_calibration_check" for row in rows) == 4
    assert sum(row["role"] == "diagnostic" for row in rows) == 16
    assert all(math.isfinite(row["mean"]) for row in rows)
