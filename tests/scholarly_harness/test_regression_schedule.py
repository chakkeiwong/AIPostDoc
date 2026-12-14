import json
from pathlib import Path

import pytest

from aipostdoc.scholarly_harness.models import (
    ArgumentUnitState,
    DocumentContract,
    DocumentState,
    EquationState,
    NodeKind,
    PartState,
)
from aipostdoc.scholarly_harness.regression import RegressionScheduler, validate_continuous_read_manifest
from aipostdoc.scholarly_harness.state_builder import initialize_run
from aipostdoc.scholarly_harness.store import HarnessStore, StoreError
from aipostdoc.scholarly_harness.tex_structure import index_tex_document


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "worker" / "argument_dense.tex"


def _contract() -> DocumentContract:
    return DocumentContract("reader", "purpose", "motivation", "answer", "payoff", "boundary", "no live edit")


def _indexed(tmp_path: Path):
    page_map = tmp_path / "pages.json"
    page_map.write_text(
        json.dumps({
            "document": {"start": 1, "end": 8},
            "part-001": {"start": 2, "end": 4},
            "section-002": {"start": 2, "end": 3},
            "section-003": {"start": 4, "end": 4},
            "part-002": {"start": 5, "end": 8},
            "section-004": {"start": 5, "end": 6},
            "section-005": {"start": 7, "end": 8},
        }),
        encoding="utf-8",
    )
    return index_tex_document(FIXTURE, page_map_path=page_map)


def _manifest(pages: list[int], source_hash: str = "candidate-tex", pdf_hash: str = "candidate-pdf") -> dict[str, object]:
    return {
        "source_hash": source_hash,
        "pdf_hash": pdf_hash,
        "pages_inspected": pages,
        "segments": [{
            "pages": pages,
            "extracted_text_path": "/tmp/extracted.txt",
            "rendered_image_path": "/tmp/rendered",
            "entry_belief": "entry",
            "exit_belief": "exit",
        }],
        "findings": [{"page": pages[0], "finding": "Exact rendered anchor."}],
        "ledger_verdicts": {
            "reader_comprehension": "candidate evidence",
            "mathematical_integrity": "not changed",
            "source_fidelity": "preserved",
            "typography_and_rendering": "all pages inspected",
        },
    }


def _prepare_store(tmp_path: Path) -> HarnessStore:
    store = HarnessStore(tmp_path / "run.sqlite3")
    index = _indexed(tmp_path)
    part_ids = [node.node_id for node in index.ordered(NodeKind.PART)]
    assert initialize_run(
        store,
        index,
        _contract(),
        part_obligations={part_id: f"obligation {part_id}" for part_id in part_ids},
        promises={"opening-promise": ("section-005",)},
    ).accepted
    store.set_metadata("candidate_source_hash", "candidate-tex")
    store.set_metadata("candidate_pdf_hash", "candidate-pdf")
    return store


def _accept_units(store: HarnessStore, part_id: str) -> None:
    for row in store.descendants(part_id):
        if row["kind"] not in {NodeKind.SECTION.value, NodeKind.SUBSECTION.value}:
            continue
        node_id = str(row["node_id"])
        store.record_parent_obligation(node_id, f"contribution for {node_id}")
        with store.transaction() as conn:
            conn.execute(
                "UPDATE parent_obligations SET status='verified',evidence_anchor='page anchor' WHERE child_id=?",
                (node_id,),
            )
            conn.execute(
                "INSERT INTO anti_local_tests(node_id,payload_json,status) VALUES (?, '{}', 'verified')",
                (node_id,),
            )
            conn.execute(
                "INSERT INTO content_dispositions(node_id,classification,status) VALUES (?, 'main_argument', 'verified')",
                (node_id,),
            )
        store.set_state(node_id, ArgumentUnitState.UNIT_ACCEPTED.value)


def _accept_document_opening(store: HarnessStore) -> None:
    for row in store.node_rows(kind=NodeKind.SECTION):
        if row["parent_id"] != "document":
            continue
        node_id = str(row["node_id"])
        store.record_parent_obligation(node_id, "Establish the document motivation.")
        with store.transaction() as conn:
            conn.execute(
                "UPDATE parent_obligations SET status='verified',evidence_anchor='opening page' WHERE child_id=?",
                (node_id,),
            )
            conn.execute(
                "INSERT INTO anti_local_tests(node_id,payload_json,status) VALUES (?, '{}', 'verified')",
                (node_id,),
            )
            conn.execute(
                "INSERT INTO content_dispositions(node_id,classification,status) VALUES (?, 'main_argument', 'verified')",
                (node_id,),
            )
        store.set_state(node_id, ArgumentUnitState.UNIT_ACCEPTED.value)


def test_continuous_manifest_rejects_selected_page_substitution() -> None:
    result = validate_continuous_read_manifest(
        _manifest([1, 3]),
        expected_source_hash="candidate-tex",
        expected_pdf_hash="candidate-pdf",
        expected_pages=[1, 2, 3],
    )
    assert not result.accepted
    assert any("cover exactly" in error for error in result.errors)


def test_part_cannot_pass_from_visited_children(tmp_path: Path) -> None:
    with _prepare_store(tmp_path) as store:
        scheduler = RegressionScheduler(store)
        _accept_document_opening(store)
        result = scheduler.verify_part_children("part-001")
        assert not result.accepted
        assert any("not parent-verified" in error for error in result.errors)
        assert store.state("part-001") == PartState.OBLIGATION_FROZEN.value


def test_second_part_requires_cumulative_read_before_global_progress(tmp_path: Path) -> None:
    with _prepare_store(tmp_path) as store:
        scheduler = RegressionScheduler(store)
        _accept_document_opening(store)
        for part_id, pages in (("part-001", [2, 3, 4]), ("part-002", [5, 6, 7, 8])):
            _accept_units(store, part_id)
            assert scheduler.verify_part_children(part_id).accepted
            assert scheduler.record_part_read(part_id, _manifest(pages)).accepted
            assert scheduler.verify_part_document_contribution(part_id, evidence_anchor=f"{part_id} exit").accepted
        blocked = scheduler.mark_all_parts_current()
        assert not blocked.accepted
        assert any("through Part 2" in error for error in blocked.errors)
        assert scheduler.record_cumulative_read("part-002", _manifest(list(range(1, 9)))).accepted
        assert scheduler.mark_all_parts_current().accepted
        assert store.state("document") == DocumentState.CUMULATIVE_CROSS_PART_REGRESSIONS_CURRENT.value


def test_later_edit_invalidates_part_cumulative_and_global_evidence(tmp_path: Path) -> None:
    with _prepare_store(tmp_path) as store:
        scheduler = RegressionScheduler(store)
        _accept_units(store, "part-001")
        assert scheduler.verify_part_children("part-001").accepted
        assert scheduler.record_part_read("part-001", _manifest([2, 3, 4])).accepted
        assert scheduler.verify_part_document_contribution("part-001", evidence_anchor="part exit").accepted
        store.record_regression(
            scope="cumulative",
            scope_id="through-part-002",
            source_hash="candidate-tex",
            pdf_hash="candidate-pdf",
            status="current",
            payload={},
        )
        store.record_regression(
            scope="global_read",
            scope_id="document",
            source_hash="candidate-tex",
            pdf_hash="candidate-pdf",
            status="current",
            payload={},
        )
        store.invalidate_aggregate_evidence(reason="later edit", changed_node_ids=["section-002"])
        assert store.state("section-002") == ArgumentUnitState.INDEXED.value
        assert store.state("part-001") == PartState.OBLIGATION_FROZEN.value
        assert store.state("document") == DocumentState.SPINE_AND_MOTIVATION_FROZEN.value
        assert not store.regression_current("part", "part-001")
        assert not store.regression_current("cumulative", "through-part-002")
        assert not store.regression_current("global_read", "document")


def test_third_part_is_blocked_until_two_part_cumulative_is_current(tmp_path: Path) -> None:
    source = tmp_path / "three_parts.tex"
    source.write_text(
        "\\documentclass{article}\n\\begin{document}\n"
        "\\part{One}\n\\section{A}\nA.\n"
        "\\part{Two}\n\\section{B}\nB.\n"
        "\\part{Three}\n\\section{C}\nC.\n\\end{document}\n",
        encoding="utf-8",
    )
    index = index_tex_document(source)
    with HarnessStore(tmp_path / "three.sqlite3") as store:
        assert initialize_run(
            store,
            index,
            _contract(),
            part_obligations={f"part-{number:03d}": "obligation" for number in range(1, 4)},
            promises={"promise": ("section-003",)},
        ).accepted
        for part_id in ("part-001", "part-002"):
            for unit in [row for row in store.descendants(part_id) if row["kind"] == NodeKind.SECTION.value]:
                store.set_state(str(unit["node_id"]), ArgumentUnitState.UNIT_ACCEPTED.value)
            store.set_state(part_id, PartState.DOCUMENT_CONTRIBUTION_VERIFIED.value)
        assert store.next_unaccepted_unit() is None
        store.record_regression(
            scope="cumulative",
            scope_id="through-part-002",
            source_hash="tex",
            pdf_hash="pdf",
            status="current",
            payload={},
        )
        assert store.next_unaccepted_unit()["node_id"] == "section-003"


def test_terminal_predicate_requires_independent_reader_and_pi(tmp_path: Path) -> None:
    with _prepare_store(tmp_path) as store:
        scheduler = RegressionScheduler(store)
        with pytest.raises(StoreError, match="independent-reader"):
            scheduler.record_pi_verdict(verdict="retain", rationale="useful")
        status = scheduler.completion_status()
        assert not status.accepted
        assert status.details["label"] == "whole_document_program_incomplete"


def test_complete_program_reaches_only_evidence_complete_terminal_label(tmp_path: Path) -> None:
    with _prepare_store(tmp_path) as store:
        scheduler = RegressionScheduler(store)
        _accept_document_opening(store)
        for part_id, pages in (("part-001", [2, 3, 4]), ("part-002", [5, 6, 7, 8])):
            _accept_units(store, part_id)
            assert scheduler.verify_part_children(part_id).accepted
            assert scheduler.record_part_read(part_id, _manifest(pages)).accepted
            assert scheduler.verify_part_document_contribution(part_id, evidence_anchor=f"{part_id} exit").accepted
        assert scheduler.record_cumulative_read("part-002", _manifest(list(range(1, 9)))).accepted
        assert scheduler.mark_all_parts_current().accepted
        assert scheduler.record_complete_document_read(_manifest(list(range(1, 9)))).accepted
        assert scheduler.record_global_comparison({
            "source_hash": "candidate-tex",
            "pdf_hash": "candidate-pdf",
            "motivation_chain": "Phenomenon to blind spot to answer target.",
            "necessity_chain": "Observation requires alternatives, then discriminating evidence.",
            "introduction_conclusion_comparison": "The conclusion answers the opening at p8.",
            "remaining_tensions": "Model selection remains explicitly open.",
            "part_handoffs": ["Part I leaves mechanism open", "Part II narrows the decision"],
        }).accepted
        scheduler.record_promise_payoff(
            "opening-promise", payoff_node_id="section-005", evidence_anchor="page 8"
        )
        assert scheduler.record_independent_reader({
            "source_hash": "candidate-tex",
            "pdf_hash": "candidate-pdf",
            "condition": "fresh_low_context_rendered_artifact_only",
            "answers": ["The question separates direct exposure from price response."],
            "remaining_failure": "No scientific model-selection claim is established.",
        }).accepted
        result = scheduler.record_pi_verdict(verdict="revise", rationale="Evidence complete; product judgment remains human.")
        assert result.accepted, result.errors
        assert result.details["label"] == "whole_document_program_evidence_complete_with_pi_verdict_recorded"
        assert "not_readability" in result.details["certification_boundary"]
