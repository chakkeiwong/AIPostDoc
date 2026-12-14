from pathlib import Path

import pytest

from aipostdoc.scholarly_harness.models import ArgumentUnitState, DocumentContract
from aipostdoc.scholarly_harness.store import HarnessStore, StoreError
from aipostdoc.scholarly_harness.tex_structure import index_tex_document
from aipostdoc.scholarly_harness.transitions import HarnessController
from aipostdoc.scholarly_harness.validators import ANTI_LOCAL_TESTS


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "worker" / "argument_dense.tex"


def _contract() -> DocumentContract:
    return DocumentContract("reader", "purpose", "motivation", "answer", "payoff", "boundary", "no live edit")


def _diagnosis(node_id: str) -> dict[str, object]:
    return {
        "frontier_id": node_id,
        "baseline_tex_hash": "tex0",
        "baseline_pdf_hash": "pdf0",
        "rendered_pages_inspected": [1],
        "reader_failure_anchors": [{
            "page": 1,
            "node_id": node_id,
            "reader_question": "Why now?",
            "missing_bridge": "Need is absent.",
            "repair_type": "prose",
            "veto_risk": "source drift",
        }],
        "parent_obligation": "Advance the parent argument.",
        "why_next_section_becomes_necessary": "A mechanism remains open.",
        "allowed_edit_anchors": [node_id],
        "scientific_nonchanges": ["Preserve the result."],
    }


def _readback(node_id: str) -> dict[str, object]:
    return {
        "frontier_id": node_id,
        "candidate_tex_hash": "tex1",
        "candidate_pdf_hash": "pdf1",
        "rendered_pages_inspected": [1],
        "anti_local_test_verdicts": {name: f"{name} evidence" for name in ANTI_LOCAL_TESTS},
        "parent_contribution_after": "The unit advances its Part.",
        "reader_entry_after": "Entry belief.",
        "reader_exit_after": "Exit belief.",
        "remaining_failure": "Mechanism remains open.",
        "next_question": "What mechanism?",
        "ledger_verdicts": {
            "reader_comprehension": "candidate pass",
            "mathematical_integrity": "not changed",
            "source_fidelity": "preserved",
            "typography_and_rendering": "page inspected",
        },
        "equation_role_verdicts": [],
        "content_dispositions_after": [{"classification": "main_argument"}],
    }


def test_diagnosis_phase_blocks_target_mutation(tmp_path: Path) -> None:
    index = index_tex_document(FIXTURE)
    with HarnessStore(tmp_path / "run.sqlite3") as store:
        store.initialize(index, _contract())
        node_id = store.next_unaccepted_unit()["node_id"]
        store.begin_work(node_id, allowed_anchors=[node_id])
        controller = HarnessController(store)
        controller.record_baseline_render(node_id, source_hash="tex0", pdf_hash="pdf0", pages=[1])
        with pytest.raises(StoreError, match="changed during diagnosis"):
            controller.record_diagnosis(node_id, _diagnosis(node_id), current_source_hash="mutated")
        assert store.state(node_id) == ArgumentUnitState.FRONTIER_DIAGNOSIS_REQUIRED.value


def test_full_unit_lifecycle_requires_fresh_verifier(tmp_path: Path) -> None:
    index = index_tex_document(FIXTURE)
    with HarnessStore(tmp_path / "run.sqlite3") as store:
        store.initialize(index, _contract())
        node_id = store.next_unaccepted_unit()["node_id"]
        store.begin_work(node_id, allowed_anchors=[node_id])
        controller = HarnessController(store)
        controller.record_baseline_render(node_id, source_hash="tex0", pdf_hash="pdf0", pages=[1])
        assert controller.record_diagnosis(node_id, _diagnosis(node_id), current_source_hash="tex0").accepted
        controller.mark_proposal_ready(node_id)
        assert controller.validate_proposal(node_id, proposed_anchors=[node_id]).accepted
        assert controller.record_edit(node_id, changed_anchors=[node_id], candidate_source_hash="tex1").accepted
        controller.require_fresh_render(node_id)
        controller.record_candidate_render(node_id, source_hash="tex1", pdf_hash="pdf1", pages=[1])
        assert controller.record_readback(node_id, _readback(node_id)).accepted
        assert controller.record_local_regression(node_id, {
            "candidate_tex_hash": "tex1", "candidate_pdf_hash": "pdf1", "status": "accepted"
        }).accepted
        verification = {
            "frontier_id": node_id,
            "candidate_tex_hash": "tex1",
            "candidate_pdf_hash": "pdf1",
            "verdict": "accepted",
            "findings": [],
            "anti_local_test_verdicts": {name: f"verified {name}" for name in ANTI_LOCAL_TESTS},
            "parent_contribution_verdict": "verified at page 1",
            "equation_role_verdicts": [],
        }
        assert not controller.record_semantic_verification(node_id, verification, verifier_condition="author").accepted
        assert controller.record_semantic_verification(node_id, verification, verifier_condition="fresh_read_only").accepted
        controller.verify_parent_contribution(node_id, evidence_anchor="page 1")
        assert store.state(node_id) == ArgumentUnitState.UNIT_ACCEPTED.value
        assert store.active_work() is None
