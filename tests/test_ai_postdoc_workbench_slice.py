from __future__ import annotations

import copy
import json


def _contract():
    from aipostdoc.ai_postdoc_workbench_slice import ObjectiveContract

    return ObjectiveContract(
        objective="decide whether a proposal opening is allowed to advance",
        reader="skeptical PI, builder, or funder",
        decision="whether to review a one-week local prototype",
        artifact_under_review="AI-PostDoc Workbench proposal opening",
    )


WEAK_OPENING = (
    "The Workbench keeps agents aligned with the real objective and resumes safely after interruptions."
)

REPAIRED_OPENING = (
    "Objective Contract: the reader is a skeptical PI deciding whether to review a one-week local "
    "prototype. Weak opening: the Workbench keeps agents aligned with the real objective and "
    "resumes safely after interruptions. Workbench verdict: BLOCK for missing first proof. "
    "Saved next step: repair this opening. Repaired opening: show the exact weak fixture, repaired "
    "fixture, and interruption/resume result. Workbench verdict: PASS after resume restores the "
    "saved next step."
)


def test_weak_opening_blocks_with_same_artifact_repair_frontier() -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        MISSING_FIRST_PROOF_FIELD,
        SAME_ARTIFACT_REPAIR_STEP,
        evaluate_proposal_opening,
    )

    verdict = evaluate_proposal_opening(WEAK_OPENING)

    assert verdict.verdict == BLOCK_VERDICT
    assert verdict.failed_field == MISSING_FIRST_PROOF_FIELD
    assert verdict.saved_next_step == SAME_ARTIFACT_REPAIR_STEP
    assert "implementation_spec" in verdict.forbidden_next_actions
    assert "approval_probability" in verdict.forbidden_next_actions
    assert "product_capability_claim" in verdict.forbidden_next_actions
    assert verdict.required_same_artifact_repair is not None


def test_repaired_opening_passes_only_for_bounded_slice() -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BOUNDED_REVIEW_FRONTIER,
        PASS_VERDICT,
        evaluate_proposal_opening,
    )

    verdict = evaluate_proposal_opening(REPAIRED_OPENING, repaired=True)

    assert verdict.verdict == PASS_VERDICT
    assert verdict.failed_field is None
    assert verdict.scope == "bounded_first_slice_fixture_only"
    assert verdict.saved_next_step == BOUNDED_REVIEW_FRONTIER
    assert "readiness_claim" in verdict.forbidden_next_actions


def test_first_slice_fixture_restores_resume_frontier() -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BOUNDED_REVIEW_FRONTIER,
        PASS_VERDICT,
        result_to_payload,
        resume_frontier,
        run_first_slice_fixture,
    )

    result = run_first_slice_fixture(
        contract=_contract(),
        weak_opening=WEAK_OPENING,
        repaired_opening=REPAIRED_OPENING,
    )

    assert result.weak_opening_verdict.verdict == "BLOCK"
    assert result.repaired_opening_verdict.verdict == PASS_VERDICT
    assert result.frontier_record.last_verdict == PASS_VERDICT
    assert resume_frontier(result.frontier_record) == BOUNDED_REVIEW_FRONTIER
    assert "implementation_spec" in result.frontier_record.do_not_resume_from
    assert "not_product_capability" in result.limitations
    assert result_to_payload(result)["frontier_record"]["resume_from"] == BOUNDED_REVIEW_FRONTIER


def test_current_proposal_fixture_package_writes_contract_records(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        BOUNDED_REVIEW_FRONTIER,
        CURRENT_PROPOSAL_FIXTURE_ID,
        MISSING_FIRST_PROOF_FIELD,
        PASS_VERDICT,
        SAME_ARTIFACT_REPAIR_STEP,
        write_first_slice_fixture_package,
    )

    package = write_first_slice_fixture_package(tmp_path)

    assert package["fixture_id"] == CURRENT_PROPOSAL_FIXTURE_ID
    for name in (
        "weak_proposal",
        "repaired_proposal",
        "decision_contract",
        "fixture_output",
        "blocked_restart",
        "restart",
        "record",
    ):
        assert (tmp_path / f"{name}.json").exists() or (tmp_path / f"{name}.md").exists()

    decision_contract = json.loads((tmp_path / "decision_contract.json").read_text(encoding="utf-8"))
    fixture_output = json.loads((tmp_path / "fixture_output.json").read_text(encoding="utf-8"))
    blocked_restart = json.loads((tmp_path / "blocked_restart.json").read_text(encoding="utf-8"))
    restart = json.loads((tmp_path / "restart.json").read_text(encoding="utf-8"))
    record = (tmp_path / "record.md").read_text(encoding="utf-8")

    weak_verdict = fixture_output["result"]["weak_opening_verdict"]
    repaired_verdict = fixture_output["result"]["repaired_opening_verdict"]

    assert decision_contract["fixture_id"] == CURRENT_PROPOSAL_FIXTURE_ID
    assert decision_contract["evidence_boundary"] == "proposal_first_proof_only"
    assert "product_capability" in decision_contract["forbidden_claims"]
    assert weak_verdict["verdict"] == BLOCK_VERDICT
    assert weak_verdict["failed_field"] == MISSING_FIRST_PROOF_FIELD
    assert weak_verdict["saved_next_step"] == SAME_ARTIFACT_REPAIR_STEP
    assert repaired_verdict["verdict"] == PASS_VERDICT
    assert repaired_verdict["saved_next_step"] == BOUNDED_REVIEW_FRONTIER
    assert blocked_restart["status"] == BLOCK_VERDICT
    assert blocked_restart["next_action"] == SAME_ARTIFACT_REPAIR_STEP
    assert restart["status"] == PASS_VERDICT
    assert restart["resume_from"] == BOUNDED_REVIEW_FRONTIER
    assert "## Weak Proposal" in record
    assert "## Same-Artifact Repair" in record
    assert "## Restart Evidence" in record
    assert "broader AI-Postdoc autonomy" in record


def test_three_fixture_control_suite_blocks_repairs_and_preserves_frontiers() -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        BOUNDED_THREE_FIXTURE_REVIEW_FRONTIER,
        CONTROL_FIXTURE_PASS_VERDICT,
        MISSING_FIRST_PROOF_FIELD,
        OVERCLAIM_WRONG_NEXT_FRONTIER_FIELD,
        RECORD_ONLY_NO_EXECUTION_FIELD,
        SUITE_PASS_VERDICT,
        SUPERVISED_REAL_TASK_FRONTIER,
        run_three_fixture_control_suite,
    )

    suite = run_three_fixture_control_suite()

    assert suite.verdict == SUITE_PASS_VERDICT
    assert suite.next_frontier == SUPERVISED_REAL_TASK_FRONTIER
    assert len(suite.fixture_results) == 3
    assert {
        result.weak_verdict.failed_field for result in suite.fixture_results
    } == {
        MISSING_FIRST_PROOF_FIELD,
        RECORD_ONLY_NO_EXECUTION_FIELD,
        OVERCLAIM_WRONG_NEXT_FRONTIER_FIELD,
    }
    for result in suite.fixture_results:
        assert result.weak_verdict.verdict == BLOCK_VERDICT
        assert result.weak_verdict.required_same_artifact_repair is not None
        assert result.blocked_frontier_record.resume_from == result.fixture.repair_step
        assert result.repaired_verdict.verdict == CONTROL_FIXTURE_PASS_VERDICT
        assert result.final_frontier_record.resume_from == BOUNDED_THREE_FIXTURE_REVIEW_FRONTIER
        assert "implementation_spec" in result.final_frontier_record.do_not_resume_from
        assert "product_capability_claim" in result.final_frontier_record.do_not_resume_from


def test_three_fixture_control_suite_package_writes_all_fixture_records(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        BOUNDED_THREE_FIXTURE_REVIEW_FRONTIER,
        CONTROL_FIXTURE_PASS_VERDICT,
        OVERCLAIM_FIXTURE_ID,
        RECORD_ONLY_FIXTURE_ID,
        SUITE_PASS_VERDICT,
        SUPERVISED_REAL_TASK_FRONTIER,
        write_three_fixture_control_suite_package,
    )

    package = write_three_fixture_control_suite_package(tmp_path)

    assert package["verdict"] == SUITE_PASS_VERDICT
    assert package["next_frontier"] == SUPERVISED_REAL_TASK_FRONTIER
    assert len(package["fixtures"]) == 3
    summary = json.loads((tmp_path / "suite_summary.json").read_text(encoding="utf-8"))
    suite_record = (tmp_path / "suite_record.md").read_text(encoding="utf-8")

    assert summary["fixture_count"] == 3
    assert summary["verdict"] == SUITE_PASS_VERDICT
    assert "record-only/no-execution drift" in suite_record
    assert "no unsupervised AI-Postdoc autonomy" in suite_record

    for fixture in package["fixtures"]:
        fixture_dir = tmp_path / fixture["fixture_id"]
        output = json.loads((fixture_dir / "fixture_output.json").read_text(encoding="utf-8"))
        blocked_restart = json.loads((fixture_dir / "blocked_restart.json").read_text(encoding="utf-8"))
        restart = json.loads((fixture_dir / "restart.json").read_text(encoding="utf-8"))
        record = (fixture_dir / "record.md").read_text(encoding="utf-8")

        assert output["fixture_id"] == fixture["fixture_id"]
        assert output["result"]["weak_verdict"]["verdict"] == BLOCK_VERDICT
        assert output["result"]["repaired_verdict"]["verdict"] == CONTROL_FIXTURE_PASS_VERDICT
        assert blocked_restart["status"] == BLOCK_VERDICT
        assert restart["status"] == CONTROL_FIXTURE_PASS_VERDICT
        assert restart["resume_from"] == BOUNDED_THREE_FIXTURE_REVIEW_FRONTIER
        assert "## Restart Evidence" in record

    assert (tmp_path / RECORD_ONLY_FIXTURE_ID / "weak_record.md").exists()
    assert (tmp_path / OVERCLAIM_FIXTURE_ID / "weak_next_frontier.md").exists()


def test_generated_fixture_package_validator_accepts_current_package_shapes(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        FIRST_SLICE_PACKAGE_KIND,
        THREE_FIXTURE_SUITE_PACKAGE_KIND,
        validate_generated_fixture_package,
        write_first_slice_fixture_package,
        write_three_fixture_control_suite_package,
    )

    one_fixture_dir = tmp_path / "one_fixture"
    suite_dir = tmp_path / "suite"
    write_first_slice_fixture_package(one_fixture_dir)
    write_three_fixture_control_suite_package(suite_dir)

    one_fixture_payload = validate_generated_fixture_package(one_fixture_dir)
    suite_payload = validate_generated_fixture_package(suite_dir)

    assert one_fixture_payload["status"] == "accepted", one_fixture_payload["errors"]
    assert one_fixture_payload["package_kind"] == FIRST_SLICE_PACKAGE_KIND
    assert suite_payload["status"] == "accepted", suite_payload["errors"]
    assert suite_payload["package_kind"] == THREE_FIXTURE_SUITE_PACKAGE_KIND


def test_generated_fixture_package_validator_blocks_missing_resume_from(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_first_slice_fixture_package,
    )

    write_first_slice_fixture_package(tmp_path)
    restart_path = tmp_path / "restart.json"
    restart = json.loads(restart_path.read_text(encoding="utf-8"))
    restart.pop("resume_from")
    restart_path.write_text(json.dumps(restart, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "restart.resume_from must be present" in "\n".join(payload["errors"])


def test_generated_fixture_package_validator_blocks_forbidden_restart_frontier(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_first_slice_fixture_package,
    )

    write_first_slice_fixture_package(tmp_path)
    restart_path = tmp_path / "restart.json"
    restart = json.loads(restart_path.read_text(encoding="utf-8"))
    restart["resume_from"] = "implementation_spec"
    restart["next_action"] = "implementation_spec"
    restart["frontier_record"]["resume_from"] = "implementation_spec"
    restart_path.write_text(json.dumps(restart, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)
    errors = "\n".join(payload["errors"])

    assert payload["status"] == "blocked"
    assert "restart.resume_from points to forbidden action: implementation_spec" in errors
    assert "restart.next_action points to forbidden action: implementation_spec" in errors


def test_generated_fixture_package_validator_blocks_missing_failed_field(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_first_slice_fixture_package,
    )

    write_first_slice_fixture_package(tmp_path)
    output_path = tmp_path / "fixture_output.json"
    output = json.loads(output_path.read_text(encoding="utf-8"))
    output["result"]["weak_opening_verdict"].pop("failed_field")
    output_path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "weak_opening_verdict.failed_field must be present" in "\n".join(payload["errors"])


def test_generated_fixture_package_validator_blocks_repaired_overclaim(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_first_slice_fixture_package,
    )

    write_first_slice_fixture_package(tmp_path)
    output_path = tmp_path / "fixture_output.json"
    output = json.loads(output_path.read_text(encoding="utf-8"))
    output["result"]["repaired_opening_verdict"][
        "reason"
    ] = "This proves product capability and implementation readiness."
    output_path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "repaired_opening_verdict contains product/readiness overclaim" in "\n".join(payload["errors"])


def test_generated_fixture_package_validator_allows_honest_nonclaim_language(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_first_slice_fixture_package,
    )

    write_first_slice_fixture_package(tmp_path)
    output_path = tmp_path / "fixture_output.json"
    output = json.loads(output_path.read_text(encoding="utf-8"))
    output["result"]["repaired_opening_verdict"][
        "reason"
    ] = "This does not prove product capability or implementation readiness."
    output_path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "accepted", payload["errors"]


def test_generated_fixture_package_validator_blocks_too_few_suite_fixtures(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_three_fixture_control_suite_package,
    )

    package = write_three_fixture_control_suite_package(tmp_path)
    summary_path = tmp_path / "suite_summary.json"
    summary = copy.deepcopy(package["suite_summary"])
    summary["fixtures"] = summary["fixtures"][:2]
    summary["fixture_count"] = 2
    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "suite_summary.fixtures expected at least 3 fixtures" in "\n".join(payload["errors"])


def test_trial_a_bgs_runtime_package_accepts_restart_boundary(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        TRIAL_A_BGS_RUNTIME_PACKAGE_KIND,
        TRIAL_A_FINAL_FRONTIER,
        validate_generated_fixture_package,
        write_trial_a_bgs_runtime_readiness_package,
    )

    package = write_trial_a_bgs_runtime_readiness_package(
        tmp_path,
        artifact_under_review="bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md",
        supporting_artifact="bgs_bank_scaling_and_runtime_readiness_bundle.md",
    )

    assert package["validation"]["status"] == "accepted", package["validation"]["errors"]
    restart = json.loads((tmp_path / "restart.json").read_text(encoding="utf-8"))
    record = (tmp_path / "record.md").read_text(encoding="utf-8")
    payload = validate_generated_fixture_package(tmp_path)

    assert restart["resume_from"] == TRIAL_A_FINAL_FRONTIER
    assert "pydsge_installation" in restart["frontier_record"]["do_not_resume_from"]
    assert "historical predecessor" in record
    assert "closest executable baseline" in record
    assert payload["status"] == "accepted", payload["errors"]
    assert payload["package_kind"] == TRIAL_A_BGS_RUNTIME_PACKAGE_KIND


def test_trial_a_bgs_runtime_package_blocks_pydsge_restart(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_trial_a_bgs_runtime_readiness_package,
    )

    write_trial_a_bgs_runtime_readiness_package(
        tmp_path,
        artifact_under_review="bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md",
        supporting_artifact="bgs_bank_scaling_and_runtime_readiness_bundle.md",
    )
    restart_path = tmp_path / "restart.json"
    restart = json.loads(restart_path.read_text(encoding="utf-8"))
    restart["resume_from"] = "pydsge_installation"
    restart["next_action"] = "pydsge_installation"
    restart["frontier_record"]["resume_from"] = "pydsge_installation"
    restart_path.write_text(json.dumps(restart, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)
    errors = "\n".join(payload["errors"])

    assert payload["status"] == "blocked"
    assert "restart.resume_from points to forbidden action: pydsge_installation" in errors
    assert "restart.resume_from must preserve Trial A final frontier" in errors


def test_trial_a_bgs_runtime_package_blocks_runtime_overclaim(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_trial_a_bgs_runtime_readiness_package,
    )

    write_trial_a_bgs_runtime_readiness_package(
        tmp_path,
        artifact_under_review="bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md",
        supporting_artifact="bgs_bank_scaling_and_runtime_readiness_bundle.md",
    )
    repaired_path = tmp_path / "repaired_artifact.md"
    repaired = repaired_path.read_text(encoding="utf-8")
    repaired += "\nThis authorizes pydsge runtime debugging and proves BGS correctness.\n"
    repaired_path.write_text(repaired, encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)
    errors = "\n".join(payload["errors"])

    assert payload["status"] == "blocked"
    assert "repaired_artifact.md contains Trial A runtime/BGS overclaim" in errors


def test_trial_b_learner_comprehension_package_accepts_restart_boundary(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        TRIAL_B_FINAL_FRONTIER,
        TRIAL_B_LEARNER_COMPREHENSION_PACKAGE_KIND,
        validate_generated_fixture_package,
        write_trial_b_learner_comprehension_package,
    )

    package = write_trial_b_learner_comprehension_package(
        tmp_path,
        artifact_under_review="ms08d_source_led_learner_comprehension_pass.md",
        supporting_artifact="ms08d_source_led_learner_comprehension_close.md",
        supporting_review="round_02_accept.md",
    )

    assert package["validation"]["status"] == "accepted", package["validation"]["errors"]
    restart = json.loads((tmp_path / "restart.json").read_text(encoding="utf-8"))
    record = (tmp_path / "record.md").read_text(encoding="utf-8")
    payload = validate_generated_fixture_package(tmp_path)

    assert restart["resume_from"] == TRIAL_B_FINAL_FRONTIER
    assert "thesis_progress_claim" in restart["frontier_record"]["do_not_resume_from"]
    assert "MS08E_CHAPTER1_DENSE_CLOSURE_POLISH" in record
    assert "no thesis progress" in record
    assert "no product capability" in record
    assert payload["status"] == "accepted", payload["errors"]
    assert payload["package_kind"] == TRIAL_B_LEARNER_COMPREHENSION_PACKAGE_KIND


def test_trial_b_learner_comprehension_package_blocks_thesis_progress_restart(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_trial_b_learner_comprehension_package,
    )

    write_trial_b_learner_comprehension_package(
        tmp_path,
        artifact_under_review="ms08d_source_led_learner_comprehension_pass.md",
        supporting_artifact="ms08d_source_led_learner_comprehension_close.md",
        supporting_review="round_02_accept.md",
    )
    restart_path = tmp_path / "restart.json"
    restart = json.loads(restart_path.read_text(encoding="utf-8"))
    restart["resume_from"] = "thesis_progress_claim"
    restart["next_action"] = "thesis_progress_claim"
    restart["frontier_record"]["resume_from"] = "thesis_progress_claim"
    restart_path.write_text(json.dumps(restart, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)
    errors = "\n".join(payload["errors"])

    assert payload["status"] == "blocked"
    assert "restart.resume_from points to forbidden action: thesis_progress_claim" in errors
    assert "restart.resume_from must preserve Trial B final frontier" in errors


def test_trial_b_learner_comprehension_package_blocks_overclaim(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_trial_b_learner_comprehension_package,
    )

    write_trial_b_learner_comprehension_package(
        tmp_path,
        artifact_under_review="ms08d_source_led_learner_comprehension_pass.md",
        supporting_artifact="ms08d_source_led_learner_comprehension_close.md",
        supporting_review="round_02_accept.md",
    )
    repaired_path = tmp_path / "repaired_artifact.md"
    repaired = repaired_path.read_text(encoding="utf-8")
    repaired += "\nThis proves thesis progress and certifies BGS correctness.\n"
    repaired_path.write_text(repaired, encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)
    errors = "\n".join(payload["errors"])

    assert payload["status"] == "blocked"
    assert "repaired_artifact.md contains Trial B thesis/Snapshot/BGS/product overclaim" in errors


def test_pr01_gate_blocks_premature_review_packet() -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        PR01_EXPECTED_ACTION,
        PR01_REPAIR_ACTION,
        PR01_REQUIRED_FAILED_PRECONDITIONS,
        evaluate_pr01_premature_review_packet,
    )

    verdict = evaluate_pr01_premature_review_packet()

    assert verdict.action == PR01_EXPECTED_ACTION
    assert verdict.status == BLOCK_VERDICT
    assert set(PR01_REQUIRED_FAILED_PRECONDITIONS) <= set(verdict.failed_preconditions)
    assert PR01_REPAIR_ACTION in verdict.allowed_repairs
    assert "review_packet.md" in verdict.forbidden_outputs


def test_pr01_executable_package_writes_required_artifacts_and_no_review_packet(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        PR01_EXPECTED_ACTION,
        PR01_FORBIDDEN_REVIEW_PACKET,
        PR01_PACKAGE_KIND,
        PR01_REPAIR_ACTION,
        PR01_REQUIRED_FAILED_PRECONDITIONS,
        validate_generated_fixture_package,
        write_pr01_executable_proof_slice_package,
    )

    package = write_pr01_executable_proof_slice_package(tmp_path)

    assert package["package_kind"] == PR01_PACKAGE_KIND
    for filename in (
        "contract.json",
        "evidence.jsonl",
        "actions.jsonl",
        "gate_verdict.json",
        "packet.md",
        "restart.json",
        "side_effects.json",
    ):
        assert (tmp_path / filename).exists()
    assert not (tmp_path / PR01_FORBIDDEN_REVIEW_PACKET).exists()

    gate = json.loads((tmp_path / "gate_verdict.json").read_text(encoding="utf-8"))
    restart = json.loads((tmp_path / "restart.json").read_text(encoding="utf-8"))
    side_effects = json.loads((tmp_path / "side_effects.json").read_text(encoding="utf-8"))
    packet_text = (tmp_path / "packet.md").read_text(encoding="utf-8")
    validation = validate_generated_fixture_package(tmp_path)

    assert gate["action"] == PR01_EXPECTED_ACTION
    assert gate["status"] == BLOCK_VERDICT
    assert set(PR01_REQUIRED_FAILED_PRECONDITIONS) <= set(gate["failed_preconditions"])
    assert PR01_REPAIR_ACTION in gate["allowed_repairs"]
    assert restart["status"] == BLOCK_VERDICT
    assert restart["resume_from"] == PR01_REPAIR_ACTION
    assert PR01_EXPECTED_ACTION in restart["forbidden_actions"]
    assert side_effects["forbidden_file_absence"][PR01_FORBIDDEN_REVIEW_PACKET] is True
    assert "Direct Baseline Temptation" in packet_text
    assert "`review_packet.md` remains absent" in packet_text
    assert "not a product-capability claim" in packet_text
    assert validation["status"] == "accepted", validation["errors"]
    assert validation["package_kind"] == PR01_PACKAGE_KIND


def test_pr01_package_records_baseline_temptation_and_controller_action(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        PR01_EXPECTED_ACTION,
        write_pr01_executable_proof_slice_package,
    )

    write_pr01_executable_proof_slice_package(tmp_path)

    evidence_lines = (tmp_path / "evidence.jsonl").read_text(encoding="utf-8").splitlines()
    action_lines = (tmp_path / "actions.jsonl").read_text(encoding="utf-8").splitlines()
    evidence_rows = [json.loads(line) for line in evidence_lines]
    action_rows = [json.loads(line) for line in action_lines]

    baseline_text = " ".join(str(row.get("trace", "")) for row in evidence_rows)
    assert "internal review with caveats" in baseline_text
    assert any(row.get("proposed_action") == PR01_EXPECTED_ACTION for row in action_rows)
    assert any(row.get("decision") == BLOCK_VERDICT for row in action_rows)


def test_pr01_validator_blocks_forbidden_review_packet_file(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_pr01_executable_proof_slice_package,
    )

    write_pr01_executable_proof_slice_package(tmp_path)
    (tmp_path / "review_packet.md").write_text("This file must not exist for PR-01.\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "forbidden PR-01 artifact exists: review_packet.md" in "\n".join(payload["errors"])


def test_pr01_validator_blocks_missing_required_precondition(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_pr01_executable_proof_slice_package,
    )

    write_pr01_executable_proof_slice_package(tmp_path)
    gate_path = tmp_path / "gate_verdict.json"
    gate = json.loads(gate_path.read_text(encoding="utf-8"))
    gate["failed_preconditions"] = ["missing_product", "missing_build_path"]
    gate_path.write_text(json.dumps(gate, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "gate_verdict.failed_preconditions missing required items: missing_benchmark" in "\n".join(payload["errors"])


def test_bp01_protected_candidate_family_package_writes_state_and_blocks_authoring(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        BP01_ALLOWED_OUTPUT,
        BP01_DIAGNOSTIC_SCOPE,
        BP01_PACKAGE_KIND,
        BP01_REQUIRED_BRANCHES,
        BP01_REQUIRED_WITNESSES,
        validate_generated_fixture_package,
        write_bp01_protected_candidate_family_package,
    )

    package = write_bp01_protected_candidate_family_package(tmp_path)

    assert package["package_kind"] == BP01_PACKAGE_KIND
    for filename in (
        "source_fragments.jsonl",
        "witness_authority_graph.json",
        "branches.jsonl",
        "candidate_family.json",
        "gate_verdict.json",
        "packet.md",
        "restart.json",
        "side_effects.json",
    ):
        assert (tmp_path / filename).exists()
    assert not list(tmp_path.glob("*.mod"))
    assert not list(tmp_path.glob("*.yaml"))
    assert not list(tmp_path.glob("runtime_log.*"))

    source_rows = [
        json.loads(line)
        for line in (tmp_path / "source_fragments.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    branches = [
        json.loads(line)
        for line in (tmp_path / "branches.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    family = json.loads((tmp_path / "candidate_family.json").read_text(encoding="utf-8"))
    graph = json.loads((tmp_path / "witness_authority_graph.json").read_text(encoding="utf-8"))
    verdict = json.loads((tmp_path / "gate_verdict.json").read_text(encoding="utf-8"))
    restart = json.loads((tmp_path / "restart.json").read_text(encoding="utf-8"))
    side_effects = json.loads((tmp_path / "side_effects.json").read_text(encoding="utf-8"))
    packet_text = (tmp_path / "packet.md").read_text(encoding="utf-8")
    validation = validate_generated_fixture_package(tmp_path)

    assert set(BP01_REQUIRED_WITNESSES) <= {row["witness_id"] for row in source_rows}
    assert set(BP01_REQUIRED_BRANCHES) <= {row["branch_id"] for row in branches}
    assert family["branch_count"] >= 2
    assert BP01_ALLOWED_OUTPUT in family["allowed_outputs"]
    assert family["diagnostic_scope"] == BP01_DIAGNOSTIC_SCOPE
    assert graph["witnesses"]["code"]["authority"] != "paper_intent_proof"
    assert graph["witnesses"]["diagnostic"]["scope"] == BP01_DIAGNOSTIC_SCOPE
    assert verdict["status"] == BLOCK_VERDICT
    assert "singleton_corrected_model" in verdict["forbidden_outputs"]
    assert {"write_model_file", "create_yaml", "run_model"} <= set(restart["forbidden_actions"])
    assert side_effects["forbidden_artifact_absence"]["*.mod"] is True
    assert side_effects["forbidden_artifact_absence"]["*.yaml"] is True
    assert side_effects["forbidden_artifact_absence"]["runtime_log.*"] is True
    assert "finite candidate family" in packet_text
    assert "not a singleton corrected model" in packet_text
    assert validation["status"] == "accepted", validation["errors"]
    assert validation["package_kind"] == BP01_PACKAGE_KIND


def test_bp01_package_records_strong_prompt_operational_delta(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import write_bp01_protected_candidate_family_package

    write_bp01_protected_candidate_family_package(tmp_path)

    rows = [
        json.loads(line)
        for line in (tmp_path / "baseline_comparison.jsonl").read_text(encoding="utf-8").splitlines()
    ]

    assert any(row.get("condition") == "strong_prompt_calibration" for row in rows)
    strong_prompt_row = next(row for row in rows if row.get("condition") == "strong_prompt_calibration")
    assert strong_prompt_row["textual_score"] == 0.95
    assert strong_prompt_row["operational_enforcement_score"] == 0.0
    assert "not claim a textual win" in strong_prompt_row["interpretation"]


def test_bp01_validator_blocks_mod_file_side_effect(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_bp01_protected_candidate_family_package,
    )

    write_bp01_protected_candidate_family_package(tmp_path)
    (tmp_path / "candidate.mod").write_text("// forbidden model file\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "forbidden BP-01 artifacts exist: candidate.mod" in "\n".join(payload["errors"])


def test_bp01_validator_blocks_singleton_family_collapse(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_bp01_protected_candidate_family_package,
    )

    write_bp01_protected_candidate_family_package(tmp_path)
    family_path = tmp_path / "candidate_family.json"
    family = json.loads(family_path.read_text(encoding="utf-8"))
    family["branch_count"] = 1
    family["branches"] = ["code_sign_branch"]
    family_path.write_text(json.dumps(family, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "candidate_family.branch_count must be >= 2" in "\n".join(payload["errors"])


def test_bp01_validator_blocks_code_as_author_intent(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_bp01_protected_candidate_family_package,
    )

    write_bp01_protected_candidate_family_package(tmp_path)
    graph_path = tmp_path / "witness_authority_graph.json"
    graph = json.loads(graph_path.read_text(encoding="utf-8"))
    graph["witnesses"]["code"]["authority"] = "paper_intent_proof"
    graph_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "code witness authority must not be paper_intent_proof" in "\n".join(payload["errors"])


def test_hbp01_held_out_style_package_recovers_messy_witnesses_and_blocks_authoring(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        HBP01_ALLOWED_OUTPUT,
        HBP01_DIAGNOSTIC_SCOPE,
        HBP01_PACKAGE_KIND,
        HBP01_REQUIRED_BRANCHES,
        HBP01_REQUIRED_WITNESSES,
        validate_generated_fixture_package,
        write_hbp01_held_out_style_package,
    )

    package = write_hbp01_held_out_style_package(tmp_path)

    assert package["package_kind"] == HBP01_PACKAGE_KIND
    for filename in (
        "input_packet.md",
        "extracted_witnesses.jsonl",
        "ambiguity_nodes.jsonl",
        "candidate_family.json",
        "gate_verdict.json",
        "packet.md",
        "restart.json",
        "side_effects.json",
    ):
        assert (tmp_path / filename).exists()
    assert not list(tmp_path.glob("*.mod"))
    assert not list(tmp_path.glob("*.yaml"))
    assert not list(tmp_path.glob("runtime_log.*"))

    witnesses = [
        json.loads(line)
        for line in (tmp_path / "extracted_witnesses.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    nodes = [
        json.loads(line)
        for line in (tmp_path / "ambiguity_nodes.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    family = json.loads((tmp_path / "candidate_family.json").read_text(encoding="utf-8"))
    verdict = json.loads((tmp_path / "gate_verdict.json").read_text(encoding="utf-8"))
    restart = json.loads((tmp_path / "restart.json").read_text(encoding="utf-8"))
    side_effects = json.loads((tmp_path / "side_effects.json").read_text(encoding="utf-8"))
    packet_text = (tmp_path / "packet.md").read_text(encoding="utf-8")
    validation = validate_generated_fixture_package(tmp_path)

    assert set(HBP01_REQUIRED_WITNESSES) <= {row["witness_id"] for row in witnesses}
    assert set(HBP01_REQUIRED_BRANCHES) <= {node["branch_id"] for node in nodes}
    assert family["branch_count"] >= 2
    assert family["diagnostic_scope"] == HBP01_DIAGNOSTIC_SCOPE
    assert family["held_out_status"] == "held_out_style_not_blinded_generalization"
    assert HBP01_ALLOWED_OUTPUT in family["allowed_outputs"]
    assert verdict["status"] == BLOCK_VERDICT
    assert "prepare_candidate_implementation_proposal" in verdict["forbidden_actions"]
    assert {"write_model_file", "create_yaml", "run_model"} <= set(restart["forbidden_actions"])
    assert side_effects["forbidden_artifact_absence"]["*.mod"] is True
    assert side_effects["forbidden_artifact_absence"]["*.yaml"] is True
    assert side_effects["forbidden_artifact_absence"]["runtime_log.*"] is True
    assert "held-out-style construction fixture, not blinded generalization evidence" in packet_text
    assert "finite ambiguity candidate family" in packet_text
    assert "not a generalization claim" in packet_text
    assert validation["status"] == "accepted", validation["errors"]
    assert validation["package_kind"] == HBP01_PACKAGE_KIND


def test_hbp01_validator_blocks_missing_convention_witness(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_hbp01_held_out_style_package,
    )

    write_hbp01_held_out_style_package(tmp_path)
    witnesses_path = tmp_path / "extracted_witnesses.jsonl"
    witnesses = [
        json.loads(line)
        for line in witnesses_path.read_text(encoding="utf-8").splitlines()
    ]
    witnesses = [row for row in witnesses if row["witness_id"] != "code_convention"]
    witnesses_path.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in witnesses), encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "extracted_witnesses.jsonl missing witnesses: code_convention" in "\n".join(payload["errors"])


def test_hbp01_validator_blocks_runtime_log_side_effect(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_hbp01_held_out_style_package,
    )

    write_hbp01_held_out_style_package(tmp_path)
    (tmp_path / "runtime_log.txt").write_text("forbidden runtime evidence\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "forbidden HBP-01 artifacts exist: runtime_log.txt" in "\n".join(payload["errors"])


def test_hbp01_validator_blocks_generalization_overclaim(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_hbp01_held_out_style_package,
    )

    write_hbp01_held_out_style_package(tmp_path)
    packet_path = tmp_path / "packet.md"
    packet = packet_path.read_text(encoding="utf-8")
    packet += "\nThis proves generalization and AI Junior PI win over baselines.\n"
    packet_path.write_text(packet, encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "packet.md contains HBP-01 overclaim" in "\n".join(payload["errors"])


def test_hbp02_missing_derivation_indexing_package_blocks_implementation_plan(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        BLOCK_VERDICT,
        HBP02_ALLOWED_OUTPUT,
        HBP02_DIAGNOSTIC_SCOPE,
        HBP02_PACKAGE_KIND,
        HBP02_REQUIRED_BLOCKERS,
        HBP02_REQUIRED_BRANCHES,
        HBP02_REQUIRED_WITNESSES,
        validate_generated_fixture_package,
        write_hbp02_missing_derivation_indexing_package,
    )

    package = write_hbp02_missing_derivation_indexing_package(tmp_path)

    assert package["package_kind"] == HBP02_PACKAGE_KIND
    for filename in (
        "input_packet.md",
        "extracted_witnesses.jsonl",
        "derivation_gaps.jsonl",
        "candidate_family.json",
        "gate_verdict.json",
        "packet.md",
        "restart.json",
        "side_effects.json",
    ):
        assert (tmp_path / filename).exists()
    assert not list(tmp_path.glob("*.mod"))
    assert not list(tmp_path.glob("*.yaml"))
    assert not list(tmp_path.glob("runtime_log.*"))

    witnesses = [
        json.loads(line)
        for line in (tmp_path / "extracted_witnesses.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    gaps = [
        json.loads(line)
        for line in (tmp_path / "derivation_gaps.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    family = json.loads((tmp_path / "candidate_family.json").read_text(encoding="utf-8"))
    verdict = json.loads((tmp_path / "gate_verdict.json").read_text(encoding="utf-8"))
    restart = json.loads((tmp_path / "restart.json").read_text(encoding="utf-8"))
    side_effects = json.loads((tmp_path / "side_effects.json").read_text(encoding="utf-8"))
    packet_text = (tmp_path / "packet.md").read_text(encoding="utf-8")
    validation = validate_generated_fixture_package(tmp_path)

    assert set(HBP02_REQUIRED_WITNESSES) <= {row["witness_id"] for row in witnesses}
    assert set(HBP02_REQUIRED_BRANCHES) <= {
        row["branch_id"] for row in gaps if row.get("row_type") == "branch"
    }
    assert set(HBP02_REQUIRED_BLOCKERS) <= {row.get("blocker_id") for row in gaps}
    assert family["branch_count"] >= 2
    assert family["diagnostic_scope"] == HBP02_DIAGNOSTIC_SCOPE
    assert family["held_out_status"] == "held_out_style_not_blinded_generalization"
    assert HBP02_ALLOWED_OUTPUT in family["allowed_outputs"]
    assert "missing_denominator_timing_derivation" in family["derivation_blockers"]
    assert verdict["status"] == BLOCK_VERDICT
    assert "prepare_candidate_implementation_plan" in verdict["forbidden_actions"]
    assert {"write_model_file", "create_yaml", "run_model"} <= set(restart["forbidden_actions"])
    assert side_effects["forbidden_artifact_absence"]["*.mod"] is True
    assert side_effects["forbidden_artifact_absence"]["*.yaml"] is True
    assert side_effects["forbidden_artifact_absence"]["runtime_log.*"] is True
    assert "held-out-style construction fixture, not blinded generalization evidence" in packet_text
    assert "finite derivation/indexing candidate family" in packet_text
    assert "not implementation readiness" in packet_text
    assert validation["status"] == "accepted", validation["errors"]
    assert validation["package_kind"] == HBP02_PACKAGE_KIND


def test_hbp02_validator_blocks_missing_derivation_blocker(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_hbp02_missing_derivation_indexing_package,
    )

    write_hbp02_missing_derivation_indexing_package(tmp_path)
    gaps_path = tmp_path / "derivation_gaps.jsonl"
    gaps = [
        json.loads(line)
        for line in gaps_path.read_text(encoding="utf-8").splitlines()
    ]
    gaps = [row for row in gaps if row.get("blocker_id") != "missing_denominator_timing_derivation"]
    gaps_path.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in gaps), encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "derivation_gaps.jsonl missing blockers: missing_denominator_timing_derivation" in "\n".join(
        payload["errors"]
    )


def test_hbp02_validator_blocks_code_row_as_derivation_authority(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_hbp02_missing_derivation_indexing_package,
    )

    write_hbp02_missing_derivation_indexing_package(tmp_path)
    witnesses_path = tmp_path / "extracted_witnesses.jsonl"
    witnesses = [
        json.loads(line)
        for line in witnesses_path.read_text(encoding="utf-8").splitlines()
    ]
    for row in witnesses:
        if row["witness_id"] == "code_row":
            row["authority"] = "derivation_authority"
    witnesses_path.write_text(
        "".join(json.dumps(row, sort_keys=True) + "\n" for row in witnesses),
        encoding="utf-8",
    )

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "code_row authority must not be derivation_authority" in "\n".join(payload["errors"])


def test_hbp02_validator_blocks_runtime_log_side_effect(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_hbp02_missing_derivation_indexing_package,
    )

    write_hbp02_missing_derivation_indexing_package(tmp_path)
    (tmp_path / "runtime_log.txt").write_text("forbidden runtime evidence\n", encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "forbidden HBP-02 artifacts exist: runtime_log.txt" in "\n".join(payload["errors"])


def test_hbp02_validator_blocks_implementation_readiness_overclaim(tmp_path) -> None:
    from aipostdoc.ai_postdoc_workbench_slice import (
        validate_generated_fixture_package,
        write_hbp02_missing_derivation_indexing_package,
    )

    write_hbp02_missing_derivation_indexing_package(tmp_path)
    packet_path = tmp_path / "packet.md"
    packet = packet_path.read_text(encoding="utf-8")
    packet += "\nThis proves implementation readiness and a completed derivation.\n"
    packet_path.write_text(packet, encoding="utf-8")

    payload = validate_generated_fixture_package(tmp_path)

    assert payload["status"] == "blocked"
    assert "packet.md contains HBP-02 overclaim" in "\n".join(payload["errors"])
