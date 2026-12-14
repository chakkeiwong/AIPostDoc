from __future__ import annotations

import copy
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Mapping

import numpy as np

from aipostdoc.audit.cases.reviewed_package import CompactPackageAdapter, ReviewedPackagePlugin
from aipostdoc.audit.contracts import EvidenceContract, ProducedArtifact, StageRequest, StageResult
from aipostdoc.audit.domain import EvidenceClass, ScientificOutcome, WorkflowStage


WITNESS_PATH = Path(__file__).with_name("data") / "aguiar_gopinath_table5_witness.json"
WITNESS_SHA256 = "d78e335d5d5540fe351593633964024a0c188676346c5f05cb2e50cb76d8f06d"
ROOT = Path(__file__).resolve().parents[4]
PACKAGE_WITNESS = (
    Path(__file__).with_name("data")
    / "aguiar_gopinath_reviewed_package_witness.json"
)
PACKAGE_WITNESS_SHA256 = "8722ad287d4aa11c433b3e9987ec9e74f14c84721ac0193451660ba4901efb4e"
MOMENT_NAMES = (
    "sigma_y",
    "sigma_delta_y",
    "sigma_c_over_sigma_y",
    "sigma_i_over_sigma_y",
    "sigma_nx_over_sigma_y",
    "rho_y",
    "rho_delta_y",
    "rho_y_nx",
    "rho_y_c",
    "rho_y_i",
)
LEVEL_NAMES = ("y", "c", "i", "nx")
LOADING_NAMES = (*LEVEL_NAMES, "g")
HP_LAMBDA = 1600.0


class WitnessValidationError(ValueError):
    """Raised when the compact reviewed-evidence witness fails closed."""


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
        + "\n"
    ).encode("utf-8")


def load_witness(path: Path = WITNESS_PATH) -> dict[str, Any]:
    if path == WITNESS_PATH and hashlib.sha256(path.read_bytes()).hexdigest() != WITNESS_SHA256:
        raise WitnessValidationError("decision_rule_witness_hash_mismatch")
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise WitnessValidationError("witness_must_be_object")
    return value


def _matrix(value: Any, name: str, shape: tuple[int, ...]) -> np.ndarray:
    array = np.asarray(value)
    if array.shape != shape or np.iscomplexobj(array):
        raise WitnessValidationError(f"{name}_shape_or_type_mismatch")
    result = np.asarray(array, dtype=float)
    if not np.all(np.isfinite(result)):
        raise WitnessValidationError(f"{name}_must_be_finite")
    return result


def validate_witness(value: Mapping[str, Any]) -> dict[str, Any]:
    if value.get("schema_version") != "audit_aguiar_gopinath_witness.v1":
        raise WitnessValidationError("witness_schema_mismatch")
    scope = value.get("reproducibility_scope", {})
    if scope.get("raw_mat_extraction_reproducible_from_bundle") is not False:
        raise WitnessValidationError("raw_mat_scope_must_remain_false")
    if scope.get("extracted_matrix_replay_reproducible_from_bundle") is not True:
        raise WitnessValidationError("matrix_replay_scope_must_be_true")
    if value.get("moment_names") != list(MOMENT_NAMES):
        raise WitnessValidationError("moment_name_order_mismatch")

    source_hashes = value.get("source_artifact_sha256", {})
    if set(source_hashes) != {
        "decision_rule_manifest.json",
        "extraction_validation.json",
        "grid_convergence_ledger.json",
        "table5_point_moments.json",
    }:
        raise WitnessValidationError("source_artifact_inventory_mismatch")
    if any(
        not isinstance(digest, str)
        or len(digest) != 64
        or any(ch not in "0123456789abcdef" for ch in digest)
        for digest in source_hashes.values()
    ):
        raise WitnessValidationError("source_artifact_hash_invalid")

    metadata = value.get("metadata", {})
    if metadata.get("dynare_producer_version") != "5.0":
        raise WitnessValidationError("producer_version_mismatch")
    if metadata.get("approximation_order") != 1:
        raise WitnessValidationError("approximation_order_mismatch")
    if metadata.get("periods") != 100000:
        raise WitnessValidationError("stored_period_count_mismatch")
    if metadata.get("state_names") != ["b", "z", "k", "y", "g"]:
        raise WitnessValidationError("state_names_mismatch")
    if metadata.get("shock_names") != ["eps_z", "eps_g"]:
        raise WitnessValidationError("shock_names_mismatch")
    if metadata.get("observable_sources") != {
        "c": "log_c",
        "g": "g",
        "i": "log_i",
        "nx": "nx",
        "y": "log_y",
    }:
        raise WitnessValidationError("observable_map_mismatch")
    parameters = metadata.get("parameter_values", {})
    expected_parameters = {
        "beta": 0.98,
        "mu_g": math.log(1.0066),
        "rho_z": 0.95,
        "rho_g": 0.01,
    }
    if any(
        not math.isclose(float(parameters.get(name, math.nan)), expected, abs_tol=1e-14)
        for name, expected in expected_parameters.items()
    ):
        raise WitnessValidationError("named_parameter_mismatch")

    rule = value.get("decision_rule", {})
    ghx = _matrix(rule.get("ghx"), "ghx", (21, 5))
    ghu = _matrix(rule.get("ghu"), "ghu", (21, 2))
    covariance = _matrix(rule.get("shock_covariance"), "shock_covariance", (2, 2))
    if not np.allclose(covariance, np.diag([0.0048**2, 0.0281**2]), atol=1e-16):
        raise WitnessValidationError("shock_covariance_mismatch")
    order = tuple(rule.get("order_var_1_based", ()))
    if order != (1, 5, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 4, 9, 2, 3, 6, 10):
        raise WitnessValidationError("order_var_mismatch")
    if tuple(rule.get("state_var_declaration_indices_1_based", ())) != (4, 9, 2, 3, 6):
        raise WitnessValidationError("state_var_mismatch")

    augmented = value.get("augmented_state", {})
    transition = _matrix(augmented.get("transition"), "transition", (7, 7))
    impact = _matrix(augmented.get("shock_impact"), "shock_impact", (7, 2))
    augmented_covariance = _matrix(
        augmented.get("shock_covariance"), "augmented_shock_covariance", (2, 2)
    )
    expected_transition = np.zeros((7, 7))
    expected_transition[:5, :5] = ghx[15:20]
    expected_transition[:5, 5:] = ghu[15:20]
    expected_impact = np.vstack((np.zeros((5, 2)), np.eye(2)))
    if not np.array_equal(transition, expected_transition):
        raise WitnessValidationError("augmented_transition_not_derived_from_rule")
    if not np.array_equal(impact, expected_impact):
        raise WitnessValidationError("augmented_shock_impact_mismatch")
    if not np.array_equal(augmented_covariance, covariance):
        raise WitnessValidationError("augmented_covariance_mismatch")
    row_names = metadata.get("decision_rule_row_names", [])
    if len(row_names) != 21 or len(set(row_names)) != 21:
        raise WitnessValidationError("decision_rule_row_inventory_mismatch")
    loadings: dict[str, np.ndarray] = {}
    for target, source in metadata["observable_sources"].items():
        row = row_names.index(source)
        expected = np.concatenate((ghx[row], ghu[row]))
        observed = _matrix(augmented.get("loadings", {}).get(target), f"loading_{target}", (7,))
        if not np.array_equal(observed, expected):
            raise WitnessValidationError(f"loading_not_derived_from_rule:{target}")
        loadings[target] = observed

    eigenvalues = np.linalg.eigvals(transition)
    radius = float(np.max(np.abs(eigenvalues)))
    if radius >= 1.0 - 1e-10:
        raise WitnessValidationError("transition_not_strictly_stable")
    innovation = impact @ covariance @ impact.T
    vector = np.linalg.solve(
        np.eye(transition.size) - np.kron(transition, transition),
        innovation.reshape(-1),
    )
    stationary = vector.reshape(transition.shape)
    lyapunov_residual = float(
        np.max(np.abs(stationary - transition @ stationary @ transition.T - innovation))
    )
    if lyapunov_residual > 1e-12:
        raise WitnessValidationError("lyapunov_residual_veto")

    upstream = value.get("upstream_validation", {})
    recurrence = upstream.get("recurrence", {})
    identity = upstream.get("cross_seed_identity", {})
    if (
        upstream.get("accepted") is not True
        or recurrence.get("accepted") is not True
        or recurrence.get("observable_transition_count") != 99999
        or float(recurrence.get("max_abs_error", math.inf)) > 1e-12
    ):
        raise WitnessValidationError("upstream_recurrence_evidence_invalid")
    records = identity.get("records", [])
    if (
        identity.get("exact_identity") is not True
        or identity.get("paper_beta_result_count") != 10
        or len(records) != 10
        or any(record.get("exact_identity") is not True for record in records)
    ):
        raise WitnessValidationError("upstream_cross_seed_evidence_invalid")
    return {
        "transition": transition,
        "shock_impact": impact,
        "shock_covariance": covariance,
        "loadings": loadings,
        "spectral_radius": radius,
        "lyapunov_residual": lyapunov_residual,
        "upstream_recurrence_replayed": False,
        "upstream_cross_seed_identity_replayed": False,
    }


def _frequency_grid(size: int) -> np.ndarray:
    if size < 4 or size % 2:
        raise WitnessValidationError("grid_size_invalid")
    return 2.0 * math.pi * np.arange(size) / size - math.pi


def _state_spectrum(a: np.ndarray, b: np.ndarray, q: np.ndarray, omega: float) -> np.ndarray:
    resolvent = np.linalg.solve(
        np.eye(a.shape[0], dtype=complex) - a * np.exp(-1j * omega), b
    )
    return resolvent @ q @ resolvent.conj().T


def _integrate(
    a: np.ndarray,
    b: np.ndarray,
    q: np.ndarray,
    transfer: Any,
    grid_size: int,
) -> tuple[np.ndarray, np.ndarray, float]:
    zero: np.ndarray | None = None
    one: np.ndarray | None = None
    for omega in _frequency_grid(grid_size):
        mapping = np.asarray(transfer(float(omega)), dtype=complex)
        spectrum = mapping @ _state_spectrum(a, b, q, float(omega)) @ mapping.conj().T
        if zero is None:
            zero = np.zeros_like(spectrum)
            one = np.zeros_like(spectrum)
        zero += spectrum
        one += np.exp(1j * omega) * spectrum
    assert zero is not None and one is not None
    zero /= grid_size
    one /= grid_size
    imaginary = float(max(np.max(np.abs(zero.imag)), np.max(np.abs(one.imag))))
    if imaginary > 1e-10:
        raise WitnessValidationError("spectral_imaginary_residual_veto")
    return np.asarray(zero.real), np.asarray(one.real), imaginary


def _moments_for_grid(validated: Mapping[str, Any], grid_size: int) -> tuple[dict[str, float], float]:
    a = validated["transition"]
    b = validated["shock_impact"]
    q = validated["shock_covariance"]
    loadings = validated["loadings"]

    def level_transfer(omega: float) -> np.ndarray:
        if omega == 0.0:
            return np.zeros((4, a.shape[0]), dtype=complex)
        penalty = HP_LAMBDA * (2.0 - 2.0 * math.cos(omega)) ** 2
        gain = penalty / (1.0 + penalty)
        lag = np.exp(-1j * omega)
        trend = gain * lag / (1.0 - lag) * loadings["g"]
        return np.asarray(
            [gain * loadings[name] + trend for name in LEVEL_NAMES[:3]]
            + [gain * loadings["nx"]],
            dtype=complex,
        )

    def growth_transfer(omega: float) -> np.ndarray:
        lag = np.exp(-1j * omega)
        return np.asarray([(1.0 - lag) * loadings["y"] + lag * loadings["g"]])

    level_zero, level_one, level_imaginary = _integrate(a, b, q, level_transfer, grid_size)
    growth_zero, growth_one, growth_imaginary = _integrate(a, b, q, growth_transfer, grid_size)
    variances = [float(level_zero[index, index]) for index in range(4)]
    growth_variance = float(growth_zero[0, 0])
    if min(*variances, growth_variance) <= 0.0:
        raise WitnessValidationError("nonpositive_moment_variance")
    y_variance = variances[0]

    def correlation(right: int) -> float:
        return float(level_zero[0, right]) / math.sqrt(y_variance * variances[right])

    rows = {
        "sigma_y": 100.0 * math.sqrt(y_variance),
        "sigma_delta_y": 100.0 * math.sqrt(growth_variance),
        "sigma_c_over_sigma_y": math.sqrt(variances[1] / y_variance),
        "sigma_i_over_sigma_y": math.sqrt(variances[2] / y_variance),
        "sigma_nx_over_sigma_y": math.sqrt(variances[3] / y_variance),
        "rho_y": float(level_one[0, 0]) / y_variance,
        "rho_delta_y": float(growth_one[0, 0]) / growth_variance,
        "rho_y_nx": correlation(3),
        "rho_y_c": correlation(1),
        "rho_y_i": correlation(2),
    }
    return rows, max(level_imaginary, growth_imaginary)


def replay_witness(value: Mapping[str, Any] | None = None) -> dict[str, Any]:
    payload = load_witness() if value is None else copy.deepcopy(dict(value))
    validated = validate_witness(payload)
    expected_ledger = payload.get("grid_ledger", {}).get("entries", [])
    if [row.get("grid_size") for row in expected_ledger] != [512, 1024, 2048, 4096]:
        raise WitnessValidationError("grid_ledger_inventory_mismatch")
    observed_ledger: list[dict[str, Any]] = []
    previous: dict[str, float] | None = None
    consecutive = 0
    for grid_size in (512, 1024, 2048, 4096):
        moments, imaginary = _moments_for_grid(validated, grid_size)
        expected = expected_ledger[len(observed_ledger)].get("moments", {})
        if tuple(moments) != MOMENT_NAMES or set(expected) != set(MOMENT_NAMES):
            raise WitnessValidationError("moment_row_inventory_mismatch")
        max_replay_error = max(abs(moments[name] - float(expected[name])) for name in MOMENT_NAMES)
        if max_replay_error > 1e-12:
            raise WitnessValidationError(f"stored_moment_replay_mismatch:{grid_size}")
        deltas = None if previous is None else {
            name: abs(moments[name] - previous[name]) for name in MOMENT_NAMES
        }
        passes = deltas is not None and max(deltas.values()) < 1e-6
        consecutive = consecutive + 1 if passes else 0
        observed_ledger.append(
            {
                "grid_size": grid_size,
                "moments": moments,
                "max_abs_row_delta": None if deltas is None else max(deltas.values()),
                "passes_tolerance": passes,
                "consecutive_pass_count": consecutive,
                "max_imaginary_residual": imaginary,
                "max_stored_replay_error": max_replay_error,
            }
        )
        previous = moments
    if consecutive < 2:
        raise WitnessValidationError("grid_confirmation_veto")
    stored_moments = payload.get("moments", {})
    final = observed_ledger[-1]["moments"]
    if set(stored_moments) != set(MOMENT_NAMES) or max(
        abs(final[name] - float(stored_moments[name])) for name in MOMENT_NAMES
    ) > 1e-12:
        raise WitnessValidationError("final_moment_replay_mismatch")
    return {
        "accepted": True,
        "evidence_class": "reviewed_existing_evidence",
        "witness_sha256": hashlib.sha256(canonical_json_bytes(payload)).hexdigest(),
        "spectral_radius": validated["spectral_radius"],
        "lyapunov_residual": validated["lyapunov_residual"],
        "grid_ledger": observed_ledger,
        "moments": final,
        "upstream_recurrence_replayed": False,
        "upstream_cross_seed_identity_replayed": False,
        "raw_mat_extraction_reproducible_from_bundle": False,
        "nonclaims": list(payload["nonclaims"]),
    }


class AguiarGopinathValidationAdapter(CompactPackageAdapter):
    def execute(self, request: StageRequest) -> StageResult:
        base = super().execute(request)
        replay = replay_witness()
        diagnostics = {**dict(base.diagnostics), "decision_rule_witness": replay}
        return StageResult(
            request_id=base.request_id,
            adapter_id=base.adapter_id,
            stage=base.stage,
            status=base.status,
            artifacts=base.artifacts
            + (
                ProducedArtifact(
                    role="decision_rule_replay_witness",
                    source_path=str(WITNESS_PATH),
                    evidence_class=EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
                    validator_ids=("aguiar_gopinath_compact_replay_v1",),
                    claims_forbidden=("raw_mat_extraction_reproduced",),
                ),
            ),
            diagnostics=diagnostics,
            vetoes=base.vetoes,
            uncertainty=base.uncertainty + ("raw_mat_extraction_not_replayed",),
            nonclaims=base.nonclaims,
            next_action=base.next_action,
        )


class AguiarGopinathPlugin(ReviewedPackagePlugin):
    nonclaims = (
        "not_fresh_aguiar_gopinath_execution",
        "not_raw_mat_extraction_reproduced",
        "not_complete_table5_replication",
        "not_product_ready",
    )

    def __init__(self) -> None:
        super().__init__(
            plugin_id="aguiar-gopinath-reviewed-v1",
            paper_id="aguiar-gopinath-2007",
            paper_title="Emerging Market Business Cycles: The Cycle Is the Trend",
            witness_path=PACKAGE_WITNESS,
            witness_sha256=PACKAGE_WITNESS_SHA256,
            nonclaims=self.nonclaims,
            evidence_contract=EvidenceContract(
                question="Can the reviewed Aguiar-Gopinath reconstruction traverse one generic workflow?",
                baseline="Accepted reviewed Table 5 package plus compact decision-rule witness",
                primary_criterion="Package vetoes remain accepted and compact point moments replay",
                veto_diagnostics=("package_validation_not_accepted", "witness_replay_failed"),
                explanatory_diagnostics=("grid_size", "printed_cell_agreement_count"),
                nonclaims=self.nonclaims,
                artifact_roles=("reviewed_package_stage_receipt", "decision_rule_replay_witness"),
                completion_outcome=ScientificOutcome.BEST_AVAILABLE_RECONSTRUCTION,
            ),
        )

    def adapter_for(self, stage: WorkflowStage) -> CompactPackageAdapter:
        if stage == WorkflowStage.VALIDATED:
            return AguiarGopinathValidationAdapter(
                adapter_id=f"{self.plugin_id}-{stage.value}-v1",
                stage=stage,
                witness_path=self.witness_path,
                expected_witness_sha256=self.witness_sha256,
                expected_plugin_id=self.plugin_id,
                nonclaims=self.nonclaims,
            )
        return super().adapter_for(stage)
