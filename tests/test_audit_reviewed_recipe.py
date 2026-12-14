from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from aipostdoc.audit.domain import AuditContractError, WorkflowStage
from aipostdoc.audit.draft import DRAFT_PRODUCER_ORDER, produce_scientific_draft
from aipostdoc.audit.reviewed_recipe import (
    L2_PRODUCER_ID,
    REVIEWED_STATUS,
    SCIENTIFIC_REVIEW_SCHEMA,
    compile_reviewed_recipe,
    review_binding_for,
    validate_reviewed_recipe_candidate,
    validate_scientific_review,
)
from aipostdoc.audit.service import (
    resume_core_run,
    run_manifest,
    run_reviewed_from_source,
    validate_core_run,
)
from aipostdoc.audit.store import sha256_file
from test_audit_manifest_recipe import _json, _write, build_manifest_fixture


def _review_fixture(
    tmp_path: Path,
    *,
    no_run: bool = False,
    failing_veto: bool = False,
) -> tuple[Path, Path, Path, Path, dict]:
    paper, corpus, recipe = build_manifest_fixture(
        tmp_path / "source", failing_veto=failing_veto
    )
    if no_run:
        certificate = _write(
            corpus / "no_run.md",
            "No complete executable route is present in this bounded fixture.\n",
        )
        recipe = copy.deepcopy(recipe)
        recipe["runtime"] = {
            "mode": "no_run",
            "cpu_only": True,
            "timeout_seconds": 30,
            "environment": {},
            "outputs": [],
            "certificate_path": certificate.relative_to(corpus).as_posix(),
            "arguments": [],
            "script": None,
            "script_sha256": None,
        }
        recipe["validation"] = {
            "document": "runtime_receipt.json",
            "checks": [],
            "primary_check_ids": [],
            "same_object_check_ids": [],
            "same_object_evidence_ids": [],
        }
        recipe["ranking"] = {"mode": "declared_order", "direction": "minimize"}
        recipe["report"]["replay"] = {"mode": "no_run", "timeout_seconds": 30}
        recipe["evidence_contract"]["veto_diagnostics"] = ["runtime_not_executed"]
        recipe["evidence_contract"]["explanatory_diagnostics"] = []
        for row in recipe["gate_coverage"]:
            if row["gate_id"] in {"executable_model_gate", "synthetic_validation_gate"}:
                row.update(
                    status="not_applicable",
                    evidence_ids=["no_run_certificate"],
                    rationale="The reviewed no-run certificate controls this unavailable route.",
                )
        _json(corpus / "audit_recipe.json", recipe)

    draft = tmp_path / "draft"
    produce_scientific_draft(paper_path=paper, corpus_root=corpus, root=draft)
    binding = review_binding_for(draft)
    review = {
        "schema_version": SCIENTIFIC_REVIEW_SCHEMA,
        "review_id": "independent-review-001",
        "decision": REVIEWED_STATUS,
        "producer_id": L2_PRODUCER_ID,
        "reviewer": {
            "reviewer_id": "scientific-reviewer-001",
            "role": "independent_source_specific_reviewer",
            "independent_from_producer": True,
        },
        "bindings": binding,
        "artifact_reviews": [
            {
                "producer": row["producer"],
                "verdict": REVIEWED_STATUS,
                "checked_evidence": [row["path"]],
                "findings": [
                    f"The bound {row['producer']} artifact was checked for this fixture with stated limits."
                ],
            }
            for row in binding["artifacts"]
        ],
        "limitations": [
            "deterministic engineering fixture only",
            "not source-specific L3 generalization evidence",
        ],
        "required_repairs": [],
        "nonclaims": list(recipe["evidence_contract"]["nonclaims"]),
        "recipe": recipe,
    }
    review_path = _json(tmp_path / "review.json", review)
    return paper, corpus, draft, review_path, review


def test_review_requires_complete_independent_bound_coverage(tmp_path: Path) -> None:
    _, corpus, draft, review_path, review = _review_fixture(tmp_path)
    result = validate_scientific_review(
        draft_root=draft, review_path=review_path, corpus_root=corpus
    )
    assert result["accepted"] is True
    assert result["review_status"] == REVIEWED_STATUS

    collision = copy.deepcopy(review)
    collision["reviewer"]["reviewer_id"] = L2_PRODUCER_ID
    collision_path = _json(tmp_path / "collision.json", collision)
    rejected = validate_scientific_review(
        draft_root=draft, review_path=collision_path, corpus_root=corpus
    )
    assert rejected["accepted"] is False
    assert "scientific_review_reviewer_producer_collision" in rejected["errors"]

    incomplete = copy.deepcopy(review)
    incomplete["artifact_reviews"].pop()
    incomplete_path = _json(tmp_path / "incomplete.json", incomplete)
    rejected = validate_scientific_review(
        draft_root=draft, review_path=incomplete_path, corpus_root=corpus
    )
    assert rejected["accepted"] is False
    assert "scientific_review_producer_coverage_invalid" in rejected["errors"]


def test_compile_is_static_bound_and_tamper_evident(tmp_path: Path) -> None:
    _, corpus, draft, review_path, _ = _review_fixture(tmp_path)
    candidate = tmp_path / "candidate"
    result = compile_reviewed_recipe(
        draft_root=draft,
        review_path=review_path,
        corpus_root=corpus,
        root=candidate,
    )
    assert result["accepted"] is True
    assert result["execution_performed"] is False
    assert result["capability_level"] == "reviewed_recipe_candidate_L3_unproven"
    compiled = json.loads(
        (candidate / "reviewed_recipe_candidate.json").read_text(encoding="utf-8")
    )
    assert compiled["exact_replication_eligible"] is False
    assert compiled["same_object_contract_declared"] is True
    assert not (candidate / "audit_recipe.json").exists()
    assert validate_reviewed_recipe_candidate(candidate, corpus_root=corpus)["accepted"]
    assert (candidate / "inputs/draft_bundle/drafts/08_report.md").is_file()

    review_snapshot = candidate / "inputs/review.json"
    review_snapshot.write_text("{}\n", encoding="utf-8")
    validation = validate_reviewed_recipe_candidate(candidate, corpus_root=corpus)
    assert validation["accepted"] is False
    assert any("review" in error for error in validation["errors"])


def test_run_reviewed_from_source_owns_draft_compile_and_no_run_close(
    tmp_path: Path,
) -> None:
    paper, corpus, _draft, review_path, _ = _review_fixture(tmp_path, no_run=True)
    result = run_reviewed_from_source(
        paper_path=paper,
        corpus_root=corpus,
        review_path=review_path,
        work_root=tmp_path / "work",
        root=tmp_path / "run",
        run_id="reviewed-source-no-run-001",
    )
    assert result["accepted"] is True
    assert result["status"] == "closed"
    assert result["review_generated"] is False
    assert result["review_authority"] == "supplied_scientific_review"
    assert Path(result["draft_root"]).is_dir()
    assert Path(result["candidate_root"]).is_dir()
    assert validate_core_run(Path(result["run_root"]))["accepted"] is True
    manifest = json.loads(
        (Path(result["run_root"]) / "manifest.json").read_text(encoding="utf-8")
    )
    assert "audit-replicate run-reviewed-from-source" in manifest["run_context"][
        "command"
    ]


def test_cli_run_reviewed_from_source_no_run(tmp_path: Path, capsys) -> None:
    from aipostdoc.cli import main

    paper, corpus, _draft, review_path, _ = _review_fixture(
        tmp_path / "fixture", no_run=True
    )
    exit_code = main(
        [
            "audit-replicate",
            "run-reviewed-from-source",
            "--paper",
            str(paper),
            "--corpus",
            str(corpus),
            "--review",
            str(review_path),
            "--work",
            str(tmp_path / "work"),
            "--out",
            str(tmp_path / "run"),
        ]
    )
    assert exit_code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["accepted"] is True
    assert payload["status"] == "closed"


def test_reviewed_command_runtime_needs_opt_in_and_resumes_existing_workflow(
    tmp_path: Path,
) -> None:
    paper, corpus, draft, review_path, _ = _review_fixture(tmp_path)
    candidate = tmp_path / "candidate"
    compile_reviewed_recipe(
        draft_root=draft,
        review_path=review_path,
        corpus_root=corpus,
        root=candidate,
    )
    with pytest.raises(
        AuditContractError, match="reviewed_command_runtime_operator_opt_in_required"
    ):
        run_manifest(
            paper_path=paper,
            corpus_root=corpus,
            reviewed_candidate_root=candidate,
            root=tmp_path / "blocked",
        )
    assert not (tmp_path / "blocked").exists()

    changed_paper = json.loads(paper.read_text(encoding="utf-8"))
    changed_paper["title"] = "Changed after scientific review"
    changed_paper_path = _json(tmp_path / "changed-paper.json", changed_paper)
    with pytest.raises(AuditContractError, match="reviewed_candidate_paper_sha256_mismatch"):
        run_manifest(
            paper_path=changed_paper_path,
            corpus_root=corpus,
            reviewed_candidate_root=candidate,
            allow_reviewed_command_runtime=True,
            root=tmp_path / "paper-drift",
        )

    run = tmp_path / "run"
    paused = run_manifest(
        paper_path=paper,
        corpus_root=corpus,
        reviewed_candidate_root=candidate,
        allow_reviewed_command_runtime=True,
        root=run,
        stop_after=WorkflowStage.CANDIDATES_READY,
    )
    assert paused["paused"] is True
    assert not (run / "workspace/runtime/runtime_receipt.json").exists()
    completed = resume_core_run(run)
    assert completed["accepted"] is True
    assert completed["status"] == "closed"
    assert completed["scientific_outcome"] == "exact_replication"
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    binding = manifest["run_context"]["reviewed_candidate"]
    assert binding["command_runtime_operator_opt_in"] is True
    assert "audit-replicate run-reviewed" in manifest["run_context"]["command"]
    assert validate_core_run(run)["accepted"] is True
    roles = {
        json.loads(line)["role"]
        for line in (run / "artifacts.jsonl").read_text(encoding="utf-8").splitlines()
    }
    assert {
        "reviewed_recipe_candidate_snapshot",
        "declared_scientific_review_snapshot",
        "l2_draft_manifest_snapshot",
        "reviewed_recipe_static_validation",
    } <= roles

    (run / "inputs/reviewed_candidate/inputs/review.json").write_text(
        "{}\n", encoding="utf-8"
    )
    assert validate_core_run(run)["accepted"] is False


def test_reviewed_no_run_closes_without_runtime_or_l3_claim(tmp_path: Path) -> None:
    paper, corpus, draft, review_path, _ = _review_fixture(tmp_path, no_run=True)
    candidate = tmp_path / "candidate"
    compile_reviewed_recipe(
        draft_root=draft,
        review_path=review_path,
        corpus_root=corpus,
        root=candidate,
    )
    run = tmp_path / "run"
    result = run_manifest(
        paper_path=paper,
        corpus_root=corpus,
        reviewed_candidate_root=candidate,
        root=run,
    )
    assert result["accepted"] is True
    assert result["status"] == "closed"
    assert result["scientific_outcome"] == "no_defensible_reconstruction"
    receipt = json.loads(
        (run / "workspace/runtime/runtime_receipt.json").read_text(encoding="utf-8")
    )
    assert receipt["mode"] == "no_run"
    assert receipt["process_count"] == 0
    assert receipt["accepted"] is False
    assert receipt["failure_class"] == "evidence_insufficient"
    assert validate_core_run(run)["accepted"] is True


def test_reviewed_recipe_repair_preserves_parent_and_candidate_provenance(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import repair_manifest_run

    failed_paper, failed_corpus, failed_draft, failed_review, _ = _review_fixture(
        tmp_path / "failed", failing_veto=True
    )
    failed_candidate = tmp_path / "failed-candidate"
    compile_reviewed_recipe(
        draft_root=failed_draft,
        review_path=failed_review,
        corpus_root=failed_corpus,
        root=failed_candidate,
    )
    parent = tmp_path / "parent"
    parent_result = run_manifest(
        paper_path=failed_paper,
        corpus_root=failed_corpus,
        reviewed_candidate_root=failed_candidate,
        allow_reviewed_command_runtime=True,
        root=parent,
    )
    assert parent_result["scientific_outcome"] == "no_defensible_reconstruction"
    parent_state = (parent / "state.json").read_bytes()

    paper, corpus, draft, review, _ = _review_fixture(tmp_path / "repaired")
    candidate = tmp_path / "repaired-candidate"
    compile_reviewed_recipe(
        draft_root=draft,
        review_path=review,
        corpus_root=corpus,
        root=candidate,
    )
    child = tmp_path / "child"
    repaired = repair_manifest_run(
        parent_root=parent,
        paper_path=paper,
        corpus_root=corpus,
        reviewed_candidate_root=candidate,
        allow_reviewed_command_runtime=True,
        root=child,
        reason="Corrected the deliberately inverted validation target.",
    )
    assert repaired["scientific_outcome"] == "exact_replication"
    assert (parent / "state.json").read_bytes() == parent_state
    manifest = json.loads((child / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["run_context"]["repair_parent"]["run_id"] == parent_result["run_id"]
    assert manifest["run_context"]["reviewed_candidate"]["review_status"] == REVIEWED_STATUS
    assert validate_core_run(child)["accepted"] is True


def test_reviewed_recipe_cli_surfaces_do_not_imply_l3(tmp_path: Path, capsys) -> None:
    from aipostdoc.cli import main

    paper, corpus, draft, review_path, _ = _review_fixture(tmp_path, no_run=True)
    candidate = tmp_path / "candidate"
    assert main(
        [
            "audit-replicate",
            "compile-reviewed",
            "--draft",
            str(draft),
            "--review",
            str(review_path),
            "--corpus",
            str(corpus),
            "--out",
            str(candidate),
        ]
    ) == 0
    compile_result = json.loads(capsys.readouterr().out)
    assert compile_result["execution_performed"] is False
    run = tmp_path / "run"
    assert main(
        [
            "audit-replicate",
            "run-reviewed",
            "--paper",
            str(paper),
            "--corpus",
            str(corpus),
            "--candidate",
            str(candidate),
            "--out",
            str(run),
        ]
    ) == 0
    run_result = json.loads(capsys.readouterr().out)
    assert run_result["scientific_outcome"] == "no_defensible_reconstruction"
    assert "L3" not in json.dumps(run_result)


def test_generic_reviewed_recipe_core_has_no_paper_branches() -> None:
    roots = [
        Path("src/aipostdoc/audit/reviewed_recipe.py"),
        Path("src/aipostdoc/audit/draft.py"),
    ]
    text = "\n".join(path.read_text(encoding="utf-8") for path in roots)
    for paper_marker in ("hodrick", "prescott", "hansen", "aguiar", "gopinath", "born", "pfeifer"):
        assert paper_marker not in text.lower()
    assert tuple(DRAFT_PRODUCER_ORDER)
