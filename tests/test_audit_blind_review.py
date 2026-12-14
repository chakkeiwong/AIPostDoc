from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from aipostdoc.audit.blind_review import (
    COVERAGE_FAMILIES,
    DISCOVERY_SCHEMA,
    RED_TEAM_SCHEMA,
    _inventory_corpus,
    COVERAGE_MECHANISMS,
    _source_diagnostics,
    bind_blind_red_team,
    ingest_blind_review,
    prepare_blind_review,
    validate_blind_review,
)
from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.store import canonical_json_bytes


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _corpus(tmp_path: Path, *, variant: str) -> Path:
    root = tmp_path / f"corpus-{variant}"
    if variant == "signal":
        _write(
            root / "paper" / "article.txt",
            "The estimator reports the mean loss over four trials.\n"
            "The implementation must use the current sample before updating state.\n",
        )
        _write(
            root / "code" / "runner.py",
            "from pathlib import Path\n"
            "def summarize(values):\n"
            "    return sum(values)\n"
            "def emit(text):\n"
            "    Path('outputs/table.txt').write_text(text)\n",
        )
        _write(root / "code" / "requirements.txt", "tomli==2.0.1\n")
    else:
        _write(
            root / "manuscript" / "methods.txt",
            "The solver stops only when every residual is below tolerance.\n"
            "Reported comparisons are descriptive means.\n",
        )
        _write(
            root / "src" / "solver.py",
            "def should_continue(residuals, tolerance):\n"
            "    return all(value > tolerance for value in residuals)\n",
        )
        _write(root / "README.md", "Run the solver module with a declared input file.\n")
    return root


def _coverage() -> list[dict[str, str]]:
    return [
        {"family": family, "status": "checked", "reason": "Inspected source."}
        for family in COVERAGE_FAMILIES
    ]


def _mechanism_coverage(inspected: list[str]) -> dict[str, list[dict[str, object]]]:
    anchor = f"{inspected[0]}:1"
    return {
        family: [
            {
                "mechanism_id": mechanism,
                "status": "checked",
                "reason": "Inspected the generic probe surface.",
                "source_anchors": [anchor],
            }
            for mechanism in mechanisms
        ]
        for family, mechanisms in COVERAGE_MECHANISMS.items()
    }


def _worker_receipt(session_id: str) -> dict:
    return {
        "session_id": session_id,
        "worker_id": "fresh-codex-worker",
        "model": "test-model",
        "provider": "test-provider",
        "fresh_context": True,
        "inherited_transcript": None,
        "os_filesystem_isolation_enforced": False,
    }


def _finding(
    *,
    finding_id: str,
    anchor: str,
    family: str = "statistics_and_output_assembly",
    evidence_class: str = "source_proven",
    verdict: str = "wrong_relative_to_stated_target",
    derivation_question: str | None = None,
    target_anchor: str = "paper/article.txt:1",
) -> dict:
    result = {
        "finding_id": finding_id,
        "family": family,
        "title": "Reported statistic differs from the implemented aggregation",
        "severity": "high",
        "evidence_class": evidence_class,
        "verdict": verdict,
        "source_anchors": [target_anchor, anchor],
        "target_source_anchors": [target_anchor],
        "computed_source_anchors": [anchor],
        "claimed_target": "Report the mean over the declared trials.",
        "computed_quantity": "The visible function returns the unnormalized sum.",
        "consequence": "The emitted statistic differs from the stated target.",
        "discriminating_check": "Evaluate the aggregation on four fixed values.",
        "nonclaim_boundary": "No runtime magnitude or historical result is inferred.",
        "mechanism_ids": [COVERAGE_MECHANISMS[family][0]],
    }
    if derivation_question is not None:
        result["derivation_question"] = derivation_question
    return result


def _results(run: Path, corpus: Path) -> tuple[dict, dict]:
    manifest = json.loads((run / "corpus_manifest.json").read_text(encoding="utf-8"))
    inspected = sorted(
        path.relative_to(corpus).as_posix() for path in corpus.rglob("*") if path.is_file()
    )
    discovery = {
        "schema_version": DISCOVERY_SCHEMA,
        "review_id": manifest["review_id"],
        "role": "discovery",
        "corpus_inventory_sha256": manifest["inventory_sha256"],
        "request_sha256": manifest["request_sha256"]["discovery"],
        "worker_receipt": _worker_receipt("fresh-discovery-001"),
        "inspected_paths": inspected,
        "coverage": _coverage(),
        "mechanism_coverage": _mechanism_coverage(inspected),
        "findings": [
            _finding(
                finding_id="SYNTH-STAT-001",
                anchor="code/runner.py:2-3",
            )
        ],
    }
    discovery["findings"][0]["mechanism_ids"] = ["estimand_and_statistic"]
    red_team = {
        "schema_version": RED_TEAM_SCHEMA,
        "review_id": manifest["review_id"],
        "role": "red_team",
        "corpus_inventory_sha256": manifest["inventory_sha256"],
        "request_sha256": manifest.get("red_team_bound_request_sha256", "pending"),
        "discovery_result_sha256": hashlib.sha256(
            canonical_json_bytes(discovery)
        ).hexdigest(),
        "worker_receipt": _worker_receipt("fresh-red-team-001"),
        "inspected_paths": inspected,
        "omission_search": _coverage(),
        "mechanism_coverage": _mechanism_coverage(inspected),
        "dispositions": [
            {
                "finding_id": "SYNTH-STAT-001",
                "disposition": "supported",
                "reason": "The stated and implemented aggregations differ directly.",
                "replacement": None,
            }
        ],
        "additions": [
            _finding(
                finding_id="SYNTH-DEPS-001",
                anchor="code/runner.py:1",
                target_anchor="code/requirements.txt:1",
                family="dependencies_and_environment",
                verdict="heuristic_only",
            )
        ],
    }
    return discovery, red_team


def _results_for_solver(run: Path, corpus: Path) -> tuple[dict, dict]:
    manifest = json.loads((run / "corpus_manifest.json").read_text(encoding="utf-8"))
    inspected = sorted(
        path.relative_to(corpus).as_posix()
        for path in corpus.rglob("*")
        if path.is_file()
    )
    discovery = {
        "schema_version": DISCOVERY_SCHEMA,
        "review_id": manifest["review_id"],
        "role": "discovery",
        "corpus_inventory_sha256": manifest["inventory_sha256"],
        "request_sha256": manifest["request_sha256"]["discovery"],
        "worker_receipt": _worker_receipt("solver-discovery-001"),
        "inspected_paths": inspected,
        "coverage": _coverage(),
        "mechanism_coverage": _mechanism_coverage(inspected),
        "findings": [
            {
                "finding_id": "SYNTH-MATH-001",
                "family": "equations_objectives_and_derivatives",
                "title": "Stopping-rule equivalence requires a derivation",
                "severity": "medium",
                "evidence_class": "mathematical_review_required",
                "verdict": "not_checked",
                "source_anchors": [
                    "manuscript/methods.txt:1",
                    "src/solver.py:1-2",
                ],
                "claimed_target": (
                    "The solver continues until every residual is below tolerance."
                ),
                "computed_quantity": (
                    "The visible predicate applies all(value > tolerance) to decide "
                    "whether to continue."
                ),
                "consequence": (
                    "The heterogeneous-residual stopping behavior cannot be called "
                    "equivalent without checking the boolean logic."
                ),
                "discriminating_check": (
                    "Derive the truth table and test residual vectors with one member "
                    "above and one below tolerance."
                ),
                "nonclaim_boundary": (
                    "No runtime convergence or numerical effect is claimed."
                ),
                "derivation_question": (
                    "Is all(residual > tolerance) logically equivalent to continuing "
                    "until every residual is below tolerance?"
                ),
            }
        ],
    }
    discovery["findings"][0]["mechanism_ids"] = ["objective_terms"]
    red_team = {
        "schema_version": RED_TEAM_SCHEMA,
        "review_id": manifest["review_id"],
        "role": "red_team",
        "corpus_inventory_sha256": manifest["inventory_sha256"],
        "request_sha256": "pending",
        "discovery_result_sha256": hashlib.sha256(
            canonical_json_bytes(discovery)
        ).hexdigest(),
        "worker_receipt": _worker_receipt("solver-red-team-001"),
        "inspected_paths": inspected,
        "omission_search": _coverage(),
        "mechanism_coverage": _mechanism_coverage(inspected),
        "dispositions": [
            {
                "finding_id": "SYNTH-MATH-001",
                "disposition": "supported",
                "reason": "The source raises a derivation question that remains unchecked.",
                "replacement": None,
            }
        ],
        "additions": [],
    }
    return discovery, red_team


def test_prepare_and_ingest_two_pass_review(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepared = prepare_blind_review(
        corpus_root=corpus, root=run, review_id="synthetic-review-001"
    )
    assert prepared["accepted"] is True
    assert prepared["controller_worker_launch_count"] == 0
    request = json.loads(
        (run / "requests/discovery_request.json").read_text(encoding="utf-8")
    )
    assert request["coverage_families"] == list(COVERAGE_FAMILIES)
    assert request["fresh_context_rule"].startswith("Use a fresh session")

    discovery, red_team = _results(run, corpus)
    discovery_path = run / "discovery.json"
    red_team_path = run / "red_team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bound = bind_blind_red_team(root=run, discovery_path=discovery_path)
    bound_packet = json.loads(
        Path(bound["red_team_bound_request_path"]).read_text(encoding="utf-8")
    )
    assert bound_packet["discovery_result"] == discovery
    assert bound_packet["discovery_result_sha256"] == hashlib.sha256(
        canonical_json_bytes(discovery)
    ).hexdigest()
    bound_manifest = json.loads(
        (run / "corpus_manifest.json").read_text(encoding="utf-8")
    )
    red_team["request_sha256"] = bound_manifest["red_team_bound_request_sha256"]
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    result = ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )
    assert result["accepted"] is True
    assert result["finding_count"] == 2
    assert result["controller_worker_launch_count"] == 0
    assert result["ingested_worker_result_count"] == 2
    merged = json.loads(
        (run / "results/merged_result.json").read_text(encoding="utf-8")
    )
    assert merged["scientific_completeness_status"] == "not_established"
    assert {row["finding_id"] for row in merged["findings"]} == {
        "SYNTH-STAT-001",
        "SYNTH-DEPS-001",
    }
    report = (run / "results/reader_report.md").read_text(encoding="utf-8")
    assert "Scientific completeness: `not_established`" in report
    assert "SYNTH-STAT-001" in report
    assert "## Coverage" in report
    assert "## Worker Receipts" in report
    assert "```json" in report
    assert (run / "results/integrity_manifest.json").is_file()
    assert validate_blind_review(run)["accepted"] is True

    (run / "results/reader_report.md").write_text("tampered\n", encoding="utf-8")
    validation = validate_blind_review(run)
    assert validation["accepted"] is False
    assert "blind_reader_report_tamper" in validation["errors"]


def test_run_manifest_request_binding_is_revalidated(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    run_manifest = json.loads((run / "run_manifest.json").read_text(encoding="utf-8"))
    run_manifest["request_sha256"]["discovery"] = "0" * 64
    (run / "run_manifest.json").write_bytes(canonical_json_bytes(run_manifest))
    with pytest.raises(
        AuditContractError, match="run_manifest_request_bindings_mismatch"
    ):
        bind_blind_red_team(root=run, discovery_path=discovery_path)


def test_prepare_rejects_generic_evaluation_material_names(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="solver")
    _write(corpus / "evaluation" / "findings.json", "{}\n")
    result = prepare_blind_review(corpus_root=corpus, root=tmp_path / "blocked")
    assert result["accepted"] is False
    assert "evaluation/findings.json" in result["contamination_hits"]


def test_prepare_rejects_contaminated_or_mutating_corpus(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    _write(corpus / "evaluation" / "answer_key.json", "{}\n")
    result = prepare_blind_review(corpus_root=corpus, root=tmp_path / "blocked")
    assert result["accepted"] is False
    assert result["controller_worker_launch_count"] == 0
    assert (tmp_path / "blocked/preflight_result.json").is_file()

    clean = _corpus(tmp_path, variant="solver")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=clean, root=run)
    _write(clean / "new_source.txt", "late mutation\n")
    discovery = run / "discovery.json"
    red_team = run / "red_team.json"
    discovery.write_text("{}\n", encoding="utf-8")
    red_team.write_text("{}\n", encoding="utf-8")
    with pytest.raises(AuditContractError, match="blind_corpus_inventory_drift"):
        ingest_blind_review(root=run, discovery_path=discovery, red_team_path=red_team)


def test_ingest_rejects_undeclared_sources_and_invalid_evidence_verdict(
    tmp_path: Path,
) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    discovery["inspected_paths"].append("../outside.txt")
    red_team["discovery_result_sha256"] = hashlib.sha256(
        canonical_json_bytes(discovery)
    ).hexdigest()
    discovery_path = run / "bad-discovery.json"
    red_team_path = run / "bad-red-team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="path_invalid"):
        bind_blind_red_team(root=run, discovery_path=discovery_path)

    run2 = tmp_path / "run2"
    prepare_blind_review(corpus_root=corpus, root=run2)
    discovery, red_team = _results(run2, corpus)
    discovery["findings"][0]["evidence_class"] = "runtime_required"
    red_team["discovery_result_sha256"] = hashlib.sha256(
        canonical_json_bytes(discovery)
    ).hexdigest()
    discovery_path = run2 / "bad-discovery.json"
    red_team_path = run2 / "bad-red-team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(
        AuditContractError, match="blind_finding_evidence_verdict_mismatch"
    ):
        bind_blind_red_team(root=run2, discovery_path=discovery_path)


def test_ingest_requires_exhaustive_dispositions_and_distinct_sessions(
    tmp_path: Path,
) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    red_team["dispositions"] = []
    discovery_path = run / "discovery.json"
    red_team_path = run / "red_team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bind_blind_red_team(root=run, discovery_path=discovery_path)
    red_team["request_sha256"] = json.loads(
        (run / "corpus_manifest.json").read_text(encoding="utf-8")
    )["red_team_bound_request_sha256"]
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    with pytest.raises(AuditContractError, match="blind_red_team_disposition_missing"):
        ingest_blind_review(
            root=run, discovery_path=discovery_path, red_team_path=red_team_path
        )

    run2 = tmp_path / "run2"
    prepare_blind_review(corpus_root=corpus, root=run2)
    discovery, red_team = _results(run2, corpus)
    red_team["worker_receipt"]["session_id"] = discovery["worker_receipt"]["session_id"]
    discovery_path = run2 / "discovery.json"
    red_team_path = run2 / "red_team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bind_blind_red_team(root=run2, discovery_path=discovery_path)
    red_team["request_sha256"] = json.loads(
        (run2 / "corpus_manifest.json").read_text(encoding="utf-8")
    )["red_team_bound_request_sha256"]
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    with pytest.raises(AuditContractError, match="blind_worker_session_reused"):
        ingest_blind_review(
            root=run2, discovery_path=discovery_path, red_team_path=red_team_path
        )


def test_red_team_cannot_claim_an_uninspected_anchor(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    discovery_path = run / "discovery.json"
    red_team_path = run / "red_team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bind_blind_red_team(root=run, discovery_path=discovery_path)
    red_team["inspected_paths"].remove("code/runner.py")
    red_team["request_sha256"] = json.loads(
        (run / "corpus_manifest.json").read_text(encoding="utf-8")
    )["red_team_bound_request_sha256"]
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    with pytest.raises(
        AuditContractError, match="blind_red_team_discovery_anchor_not_inspected"
    ):
        ingest_blind_review(
            root=run, discovery_path=discovery_path, red_team_path=red_team_path
        )


def test_request_binding_binary_anchor_and_derivation_question_fail_closed(
    tmp_path: Path,
) -> None:
    corpus = _corpus(tmp_path, variant="solver")
    _write(corpus / "paper" / "appendix.pdf", "%PDF-static-fixture\n")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results_for_solver(run, corpus)
    discovery["request_sha256"] = "0" * 64
    discovery_path = run / "bad-request.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="request_binding_mismatch"):
        bind_blind_red_team(root=run, discovery_path=discovery_path)

    run2 = tmp_path / "run2"
    prepare_blind_review(corpus_root=corpus, root=run2)
    discovery, _ = _results_for_solver(run2, corpus)
    discovery["findings"][0]["source_anchors"] = ["paper/appendix.pdf:1"]
    discovery_path = run2 / "bad-binary-anchor.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="anchor_nontext_file"):
        bind_blind_red_team(root=run2, discovery_path=discovery_path)

    run3 = tmp_path / "run3"
    prepare_blind_review(corpus_root=corpus, root=run3)
    discovery, _ = _results_for_solver(run3, corpus)
    del discovery["findings"][0]["derivation_question"]
    discovery_path = run3 / "missing-derivation-question.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="derivation_question"):
        bind_blind_red_team(root=run3, discovery_path=discovery_path)


def test_cli_prepare_and_ingest(tmp_path: Path, capsys) -> None:
    from aipostdoc.cli import main

    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    assert main(
        [
            "audit-replicate",
            "blind-review-prepare",
            "--corpus",
            str(corpus),
            "--out",
            str(run),
            "--review-id",
            "synthetic-cli-review",
        ]
    ) == 0
    assert json.loads(capsys.readouterr().out)["controller_worker_launch_count"] == 0
    discovery, red_team = _results(run, corpus)
    discovery_path = run / "discovery.json"
    red_team_path = run / "red_team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    assert main(
        [
            "audit-replicate",
            "blind-review-bind-red-team",
            "--run",
            str(run),
            "--discovery",
            str(discovery_path),
        ]
    ) == 0
    capsys.readouterr()
    red_team["request_sha256"] = json.loads(
        (run / "corpus_manifest.json").read_text(encoding="utf-8")
    )["red_team_bound_request_sha256"]
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    assert main(
        [
            "audit-replicate",
            "blind-review-ingest",
            "--run",
            str(run),
            "--discovery",
            str(discovery_path),
            "--red-team",
            str(red_team_path),
        ]
    ) == 0
    assert json.loads(capsys.readouterr().out)["finding_count"] == 2
    assert main(
        [
            "audit-replicate",
            "blind-review-validate",
            "--run",
            str(run),
        ]
    ) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True


def test_second_unrelated_fixture_exercises_not_checked_matrix(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="solver")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results_for_solver(run, corpus)
    discovery_path = run / "discovery.json"
    red_team_path = run / "red_team.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bind_blind_red_team(root=run, discovery_path=discovery_path)
    red_team["request_sha256"] = json.loads(
        (run / "corpus_manifest.json").read_text(encoding="utf-8")
    )["red_team_bound_request_sha256"]
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    result = ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )
    assert result["finding_count"] == 1
    report = (run / "results/reader_report.md").read_text(encoding="utf-8")
    assert "Derivation question:" in report


def test_bound_discovery_cannot_be_substituted(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bind_blind_red_team(root=run, discovery_path=discovery_path)

    discovery["findings"][0]["title"] = "Substituted after binding"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    red_team["request_sha256"] = json.loads(
        (run / "corpus_manifest.json").read_text(encoding="utf-8")
    )["red_team_bound_request_sha256"]
    red_team["discovery_result_sha256"] = hashlib.sha256(
        canonical_json_bytes(discovery)
    ).hexdigest()
    red_team_path = run / "red-team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    with pytest.raises(AuditContractError, match="discovery_not_bound_object"):
        ingest_blind_review(
            root=run, discovery_path=discovery_path, red_team_path=red_team_path
        )


def test_source_proven_requires_target_and_computed_anchor_roles(
    tmp_path: Path,
) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    del discovery["findings"][0]["target_source_anchors"]
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="target_anchors_missing"):
        bind_blind_red_team(root=run, discovery_path=discovery_path)


def test_source_gap_may_partition_supplied_source_anchors(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    discovery["findings"][0]["evidence_class"] = "source_gap"
    discovery["findings"][0]["verdict"] = "unsupported"
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    assert bind_blind_red_team(root=run, discovery_path=discovery_path)["accepted"] is True


def test_run_contract_and_isolation_claims_fail_closed(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    discovery["worker_receipt"]["os_filesystem_isolation_enforced"] = True
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="os_isolation_unverified"):
        bind_blind_red_team(root=run, discovery_path=discovery_path)

    run2 = tmp_path / "run2"
    prepare_blind_review(corpus_root=corpus, root=run2)
    run_manifest = json.loads((run2 / "run_manifest.json").read_text(encoding="utf-8"))
    run_manifest["author_code_execution"] = True
    (run2 / "run_manifest.json").write_bytes(canonical_json_bytes(run_manifest))
    discovery, _ = _results(run2, corpus)
    discovery_path = run2 / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="contract_tamper"):
        bind_blind_red_team(root=run2, discovery_path=discovery_path)


def test_worker_receipt_rejects_undeclared_capability_claims(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    for field, value in (
        ("network_isolation_enforced", True),
        ("author_code_executed", True),
        ("independent_provider_review", True),
    ):
        run = tmp_path / f"run-{field}"
        prepare_blind_review(corpus_root=corpus, root=run)
        discovery, _ = _results(run, corpus)
        discovery["worker_receipt"][field] = value
        discovery_path = run / "discovery.json"
        discovery_path.write_bytes(canonical_json_bytes(discovery))
        with pytest.raises(AuditContractError, match="receipt_unexpected_fields"):
            bind_blind_red_team(root=run, discovery_path=discovery_path)


def test_coverage_rows_reject_undeclared_claim_fields(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    discovery["coverage"][0]["complete_defect_discovery"] = True
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="row_unexpected_fields"):
        bind_blind_red_team(root=run, discovery_path=discovery_path)


@pytest.mark.parametrize(
    "mutation,pattern",
    [
        (lambda payload: payload["mechanism_coverage"]["claims_and_target_objects"].pop(), "mechanisms_incomplete"),
        (lambda payload: payload["mechanism_coverage"]["claims_and_target_objects"][0].update(source_anchors=[]), "checked_without_anchors"),
        (lambda payload: payload["mechanism_coverage"]["claims_and_target_objects"][0].update(mechanism_id="unknown_probe"), "mechanism_invalid"),
    ],
)
def test_mechanism_coverage_rejects_omission_and_overclaim(
    tmp_path: Path, mutation, pattern: str
) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    mutation(discovery)
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match=pattern):
        bind_blind_red_team(root=run, discovery_path=discovery_path)


def test_finding_mechanism_must_match_family(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    discovery["findings"][0]["mechanism_ids"] = ["termination_or_convergence"]
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="primary_family_mechanism_missing"):
        bind_blind_red_team(root=run, discovery_path=discovery_path)


def test_reader_report_preserves_mechanism_coverage(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bound = bind_blind_red_team(root=run, discovery_path=discovery_path)
    red_team["request_sha256"] = bound["red_team_bound_request_sha256"]
    red_team_path = run / "red_team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    ingest_blind_review(root=run, discovery_path=discovery_path, red_team_path=red_team_path)
    report = (run / "results/reader_report.md").read_text(encoding="utf-8")
    assert "## Mechanism Coverage" in report
    assert "`estimand_and_statistic`" in report


def test_flat_mechanism_coverage_is_normalized(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    discovery["mechanism_coverage"] = [
        row
        for family in COVERAGE_FAMILIES
        for row in discovery["mechanism_coverage"][family]
    ]
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bound = bind_blind_red_team(root=run, discovery_path=discovery_path)
    bound_packet = json.loads(
        (run / "requests/red_team_bound_request.json").read_text(encoding="utf-8")
    )
    red_team["discovery_result_sha256"] = bound_packet["discovery_result_sha256"]
    red_team["mechanism_coverage"] = [
        row
        for family in COVERAGE_FAMILIES
        for row in red_team["mechanism_coverage"][family]
    ]
    red_team["request_sha256"] = bound["red_team_bound_request_sha256"]
    red_team_path = run / "red_team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    result = ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )
    assert result["validation"]["accepted"] is True


def test_qualified_flat_mechanism_ids_are_normalized(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    for payload in (discovery, red_team):
        payload["mechanism_coverage"] = [
            {**row, "mechanism_id": f"{family}.{row['mechanism_id']}"}
            for family in COVERAGE_FAMILIES
            for row in payload["mechanism_coverage"][family]
        ]
        if "findings" in payload:
            for finding in payload["findings"]:
                family = finding["family"]
                finding["mechanism_ids"] = [
                    f"{family}.{mechanism}" if "." not in mechanism else mechanism
                    for mechanism in finding["mechanism_ids"]
                ]
        for finding in payload.get("additions", []):
            family = finding["family"]
            finding["mechanism_ids"] = [
                f"{family}.{mechanism}" if "." not in mechanism else mechanism
                for mechanism in finding["mechanism_ids"]
            ]
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bound = bind_blind_red_team(root=run, discovery_path=discovery_path)
    bound_packet = json.loads(
        (run / "requests/red_team_bound_request.json").read_text(encoding="utf-8")
    )
    red_team["discovery_result_sha256"] = bound_packet["discovery_result_sha256"]
    red_team["request_sha256"] = bound["red_team_bound_request_sha256"]
    red_team_path = run / "red_team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    result = ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )
    assert result["validation"]["accepted"] is True


def test_stata_do_files_are_valid_text_anchor_sources(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    _write(corpus / "code" / "analysis.do", "summarize value\n")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    discovery["findings"][0]["source_anchors"].append("code/analysis.do:1")
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    assert bind_blind_red_team(root=run, discovery_path=discovery_path)["accepted"] is True


def test_role_anchor_subranges_may_be_covered_by_source_span(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    finding = discovery["findings"][0]
    finding["source_anchors"] = ["code/runner.py:1-4"]
    finding["target_source_anchors"] = ["code/runner.py:2-3"]
    finding["computed_source_anchors"] = ["code/runner.py:3"]
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    assert bind_blind_red_team(root=run, discovery_path=discovery_path)["accepted"] is True


def test_contamination_rules_are_precise_and_normalized(tmp_path: Path) -> None:
    clean = _corpus(tmp_path, variant="solver")
    _write(clean / "references.bib", "@article{x}\n")
    _write(clean / "results" / "author_table.csv", "x\n")
    _write(clean / "benchmark" / "results.csv", "metric,value\n")
    _write(clean / "reference" / "results.json", "{}\n")
    assert prepare_blind_review(corpus_root=clean, root=tmp_path / "clean-run")[
        "accepted"
    ] is True

    contaminated = _corpus(tmp_path, variant="signal")
    _write(contaminated / "answerkey.json", "{}\n")
    result = prepare_blind_review(
        corpus_root=contaminated, root=tmp_path / "blocked-run"
    )
    assert result["accepted"] is False
    assert "answerkey.json" in result["contamination_hits"]

    for relative in (
        "prior_review/notes.txt",
        "answer_key/notes.txt",
        "results/review_ledger.json",
        "evaluation/notes.txt",
    ):
        contaminated = _corpus(tmp_path, variant=f"blocked-{relative.replace('/', '-')}")
        _write(contaminated / relative, "prior material\n")
        result = prepare_blind_review(
            corpus_root=contaminated,
            root=tmp_path / f"blocked-{relative.replace('/', '-')}-run",
        )
        assert result["accepted"] is False
        assert relative in result["contamination_hits"]


def test_prepare_rejects_symlink_corpus_root(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="symlink-target")
    link = tmp_path / "symlink-corpus"
    link.symlink_to(corpus, target_is_directory=True)
    with pytest.raises(AuditContractError, match="regular_directory"):
        prepare_blind_review(corpus_root=link, root=tmp_path / "symlink-run")


def test_finding_schema_rejects_undeclared_claim_fields(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, _ = _results(run, corpus)
    discovery["findings"][0]["runtime_conclusion"] = (
        "The author program definitely crashes at runtime."
    )
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    with pytest.raises(AuditContractError, match="unexpected_fields"):
        bind_blind_red_team(root=run, discovery_path=discovery_path)


def test_bind_and_ingest_are_idempotent_for_same_inputs(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="signal")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results(run, corpus)
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    first = bind_blind_red_team(root=run, discovery_path=discovery_path)
    second = bind_blind_red_team(root=run, discovery_path=discovery_path)
    assert first["red_team_bound_request_sha256"] == second[
        "red_team_bound_request_sha256"
    ]
    assert second["resumed"] is True

    red_team["request_sha256"] = first["red_team_bound_request_sha256"]
    red_team_path = run / "red-team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    first_ingest = ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )
    second_ingest = ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )
    assert first_ingest["validation"]["accepted"] is True
    assert second_ingest["validation"]["accepted"] is True

    rebound = bind_blind_red_team(root=run, discovery_path=discovery_path)
    assert rebound["resumed"] is True
    assert rebound["completed_state_preserved"] is True
    assert validate_blind_review(run)["accepted"] is True


def test_empty_discovery_and_narrowed_report_are_supported(tmp_path: Path) -> None:
    corpus = _corpus(tmp_path, variant="solver")
    run = tmp_path / "empty-run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results_for_solver(run, corpus)
    discovery["findings"] = []
    red_team["discovery_result_sha256"] = hashlib.sha256(
        canonical_json_bytes(discovery)
    ).hexdigest()
    red_team["dispositions"] = []
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bound = bind_blind_red_team(root=run, discovery_path=discovery_path)
    red_team["request_sha256"] = bound["red_team_bound_request_sha256"]
    red_team_path = run / "red-team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    assert ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )["finding_count"] == 0

    narrowed_run = tmp_path / "narrowed-run"
    prepare_blind_review(corpus_root=corpus, root=narrowed_run)
    discovery, red_team = _results_for_solver(narrowed_run, corpus)
    replacement = dict(discovery["findings"][0])
    replacement["title"] = "Narrowed stopping-rule concern"
    red_team["dispositions"][0] = {
        "finding_id": replacement["finding_id"],
        "disposition": "narrowed",
        "reason": "Only the mixed-residual case remains unresolved.",
        "replacement": replacement,
    }
    discovery_path = narrowed_run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bound = bind_blind_red_team(root=narrowed_run, discovery_path=discovery_path)
    red_team["request_sha256"] = bound["red_team_bound_request_sha256"]
    red_team_path = narrowed_run / "red-team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    ingest_blind_review(
        root=narrowed_run,
        discovery_path=discovery_path,
        red_team_path=red_team_path,
    )
    report = (narrowed_run / "results/reader_report.md").read_text(encoding="utf-8")
    assert "Replacement SYNTH-MATH-001: Narrowed stopping-rule concern" in report


def test_rejected_finding_report_preserves_full_scientific_record(
    tmp_path: Path,
) -> None:
    corpus = _corpus(tmp_path, variant="solver")
    run = tmp_path / "run"
    prepare_blind_review(corpus_root=corpus, root=run)
    discovery, red_team = _results_for_solver(run, corpus)
    red_team["dispositions"][0] = {
        "finding_id": "SYNTH-MATH-001",
        "disposition": "rejected",
        "reason": "The concern was not established as a final finding.",
        "replacement": None,
    }
    discovery_path = run / "discovery.json"
    discovery_path.write_bytes(canonical_json_bytes(discovery))
    bound = bind_blind_red_team(root=run, discovery_path=discovery_path)
    red_team["request_sha256"] = bound["red_team_bound_request_sha256"]
    red_team_path = run / "red-team.json"
    red_team_path.write_bytes(canonical_json_bytes(red_team))
    ingest_blind_review(
        root=run, discovery_path=discovery_path, red_team_path=red_team_path
    )
    report = (run / "results/reader_report.md").read_text(encoding="utf-8")
    assert "#### SYNTH-MATH-001: Stopping-rule equivalence requires a derivation" in report
    assert "- Severity: `medium`" in report
    assert "- Evidence class: `mathematical_review_required`" in report
    assert "- Verdict: `not_checked`" in report
    assert "- Consequence:" in report
    assert "- Smallest discriminating check:" in report
    assert "- Nonclaim boundary:" in report
    assert "- Derivation question:" in report
    assert "manuscript/methods.txt:1" in report
    assert "src/solver.py:1-2" in report


def test_source_diagnostics_package_order_is_deterministic(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _write(corpus / "alpha" / "src" / "one.py", "import json\n")
    _write(corpus / "alpha" / "tests" / "test_one.py", "import unittest\n")
    _write(corpus / "beta" / "src" / "two.py", "import pathlib\n")

    first = _source_diagnostics(corpus, _inventory_corpus(corpus))
    second = _source_diagnostics(corpus, list(reversed(_inventory_corpus(corpus))))

    assert first == second
    assert [row["root"] for row in first["packages"]] == sorted(
        row["root"] for row in first["packages"]
    )
