import importlib.util
import json
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "scholarly_hierarchical_readability.py"
SPEC = importlib.util.spec_from_file_location("scholarly_hierarchical_readability", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def _fixture(tmp_path: Path) -> tuple[Path, Path]:
    tex = tmp_path / "doc.tex"
    tex.write_text(
        "\\documentclass{article}\n\\begin{document}\n"
        "\\part{Argument}\n\\section{Mechanism}\n\\subsection{Detail}\n"
        "Before.\\begin{equation}x=y\\label{eq:key}\\end{equation}\n"
        "\\end{document}\n",
        encoding="utf-8",
    )
    tex.with_suffix(".toc").write_text(
        "\\contentsline {part}{I Argument}{1}{part.1}%\n"
        "\\contentsline {section}{1 Mechanism}{1}{section.1}%\n"
        "\\contentsline {subsection}{1.1 Detail}{1}{subsection.1.1}%\n",
        encoding="utf-8",
    )
    tex.with_suffix(".aux").write_text("\\newlabel{eq:key}{{1}{1}}\n", encoding="utf-8")
    pdf = tmp_path / "doc.pdf"
    pdf.write_bytes(b"%PDF-1.4\n1 0 obj <</Type /Page>> endobj\n%%EOF")
    return tex, pdf


def _baseline(tex: Path) -> Path:
    baseline = tex.with_name("baseline.tex")
    baseline.write_text(tex.read_text(encoding="utf-8").replace("Before.", "Earlier."), encoding="utf-8")
    return baseline


def _fill(manifest: dict) -> None:
    words = {
        "target_reader": "A prepared reader with the stated prerequisites.",
        "document_purpose": "Teach a source-grounded cumulative argument.",
        "whole_document_question": "What explanation survives the evidence?",
        "answer_target": "A bounded answer to the stated question.",
        "claim_boundary": "No truth or acceptance claim follows from this ledger.",
        "promise_payoff": "The conclusion answers the opening question and names the next frontier.",
    }
    manifest["contract"].update(words)
    manifest["reviews"]["document"].update(words)
    for row in manifest["reviews"]["parts"].values():
        row.update({
            "reader_need": "This evidence class is needed to discriminate the live alternatives.",
            "cumulative_update": "The reader's explanation changes because this Part separates two mechanisms.",
            "next_part_need": "The next Part is needed to test the unresolved mechanism.",
            "density_disposition": "retain_main",
            "evidence_anchor": "Rendered Part opening and closing pages.",
        })
    for row in manifest["reviews"]["arguments"].values():
        row.update({
            "local_puzzle": "The preceding object cannot explain the observed distinction.",
            "prior_insufficiency": "The prior object records exposure but not the mechanism.",
            "smallest_new_object": "The smallest new object is the displayed relation.",
            "contribution": "This section distinguishes the candidate mechanism from its comparator.",
            "boundary": "The source does not establish a broader causal or structural claim.",
            "exit_question": "Which remaining mechanism must the next section discriminate?",
            "anti_local_tests": {
                key: {"verdict": "pass", "rationale": "The section retains a necessary step in the argument.", "evidence_anchor": "Rendered section transition."}
                for key in MODULE.WHOLE.ANTI_LOCAL_TESTS
            },
        })
    for row in manifest["reviews"]["supports"].values():
        row.update({
            "local_role": "This detail supplies the source qualification needed by the parent argument.",
            "unresolved_question": "What boundary remains after this detail?",
            "rollup": "supports_parent",
            "evidence_anchor": "Rendered support-section page and adjacent boundary paragraph.",
        })
    for row in manifest["reviews"]["equations"].values():
        row.update({"review_state": "continuously_read", "classification": "mechanism_bearing"})
        for field in MODULE.WHOLE.MECHANISM_EQUATION_FIELDS:
            row[field] = "The equation's role and boundary are explained beside the display."
    for row in manifest["density_candidates"]:
        row.update({"disposition": "retain_main", "reader_route": "Read the Part bridge before the technical details."})
    for row in manifest["global_audits"].values():
        row.update({"status": "pass", "evidence_anchor": "Opening, transitions, and conclusion."})
    manifest["artifact_delta"].update({"candidate_tex_sha256": manifest["document"]["tex_sha256"], "candidate_source_tree_sha256": manifest["document"]["source_tree_sha256"], "baseline_tex_sha256": "different-baseline", "body_changed": True, "reader_facing_delta": "Added a genuine bridge before the formal object."})


def _fill_final_regressions(manifest: dict) -> None:
    tex_hash = manifest["document"]["tex_sha256"]
    source_tree_hash = manifest["document"]["source_tree_sha256"]
    pdf_hash = manifest["document"]["pdf_sha256"]

    def row() -> dict:
        return {
            "tex_sha256": tex_hash,
            "source_tree_sha256": source_tree_hash,
            "pdf_sha256": pdf_hash,
            "verdict": "pass",
            "entry_state": "The reader enters with the question established by the prior argument.",
            "contribution": "The rendered span advances the cumulative explanation without changing its claim boundary.",
            "exit_state": "The reader leaves with one mechanism distinguished and the next uncertainty explicit.",
            "next_question": "Which remaining evidence can discriminate the unresolved alternative?",
            "evidence_anchor": "The complete rendered span and its entry and exit transitions.",
        }

    part_ids = [
        node["id"] for node in manifest["inventory"]["nodes"] if node["node_class"] == "part"
    ]
    manifest["regressions"]["parts"] = [dict(row(), part_id=part_id) for part_id in part_ids]
    manifest["regressions"]["cumulative"] = [
        dict(row(), part_ids=part_ids[:end]) for end in range(2, len(part_ids) + 1, 2)
    ]
    manifest["regressions"]["document"] = row()


def test_init_builds_hierarchy_and_density_candidates(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    manifest = MODULE._new_manifest(tex, pdf)
    assert manifest["inventory"]["nodes"][0]["node_class"] == "document"
    assert {node["node_class"] for node in manifest["inventory"]["nodes"]} >= {"part", "argument_section", "support_section"}
    equation = next(node for node in manifest["inventory"]["nodes"] if node["node_class"] == "equation")
    assert equation["parent_id"] in {node["id"] for node in manifest["inventory"]["nodes"]}
    assert len([node for node in manifest["inventory"]["nodes"] if node["node_class"] == "equation"]) == 1
    part = next(node for node in manifest["inventory"]["nodes"] if node["node_class"] == "part")
    assert part["page_start"] == 1
    assert part["page_end"] == 1


def test_init_keeps_chapter_node_class_separate(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "\\part{Argument}\n\\section{Mechanism}",
            "\\part{Argument}\n\\chapter{Chapter route}\n\\section{Mechanism}",
        ),
        encoding="utf-8",
    )
    tex.with_suffix(".toc").write_text(
        tex.with_suffix(".toc").read_text(encoding="utf-8").replace(
            "\\contentsline {section}",
            "\\contentsline {chapter}{1 Chapter route}{1}{chapter.1}%\n\\contentsline {section}",
            1,
        ),
        encoding="utf-8",
    )
    manifest = MODULE._new_manifest(tex, pdf)
    chapter = next(node for node in manifest["inventory"]["nodes"] if node["node_class"] == "chapter")
    part = next(node for node in manifest["inventory"]["nodes"] if node["node_class"] == "part")
    assert chapter["parent_id"] == part["id"]
    assert "chapters" in manifest["reviews"]


def test_validate_rejects_missing_hierarchical_obligations(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    path = tmp_path / "manifest.json"
    MODULE._write_json(path, MODULE._new_manifest(tex, pdf))
    result = MODULE.validate_manifest(path)
    assert not result["accepted"]
    assert any("reviews.document" in error for error in result["errors"])


def test_validate_accepts_filled_diagnosis_only_as_process_evidence(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    path = tmp_path / "manifest.json"
    manifest = MODULE._new_manifest(tex, pdf)
    _fill(manifest)
    manifest["stage"] = "diagnosis"
    manifest["claim_scope"] = "diagnosis_complete"
    MODULE._write_json(path, manifest)
    result = MODULE.validate_manifest(path)
    assert result["accepted"], result["errors"]
    assert result["certification"] == "hierarchical_process_evidence_complete_not_readability_certified"


def test_no_delta_is_rejected_for_final_candidate(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    baseline = tex.with_name("same-body.tex")
    baseline.write_text(tex.read_text(encoding="utf-8"), encoding="utf-8")
    path = tmp_path / "manifest.json"
    manifest = MODULE._new_manifest(tex, pdf, baseline)
    _fill(manifest)
    manifest["stage"] = "final"
    manifest["claim_scope"] = "author_repaired_and_regressed_independent_reader_pending"
    manifest["artifact_delta"].update({
        "baseline_tex_path": str(baseline.resolve()),
        "baseline_tex_sha256": MODULE.WHOLE._sha256(baseline),
        "body_changed": False,
    })
    _fill_final_regressions(manifest)
    MODULE._write_json(path, manifest)
    result = MODULE.validate_manifest(path)
    assert not result["accepted"]
    assert any("reader-facing body delta" in error for error in result["errors"])


def test_final_candidate_accepts_bound_body_delta_and_exact_regressions(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    baseline = _baseline(tex)
    path = tmp_path / "manifest.json"
    manifest = MODULE._new_manifest(tex, pdf, baseline)
    _fill(manifest)
    manifest["artifact_delta"].update({
        "baseline_tex_path": str(baseline.resolve()),
        "baseline_tex_sha256": MODULE.WHOLE._sha256(baseline),
    })
    manifest["stage"] = "final"
    manifest["claim_scope"] = "author_repaired_and_regressed_independent_reader_pending"
    _fill_final_regressions(manifest)
    MODULE._write_json(path, manifest)
    result = MODULE.validate_manifest(path)
    assert result["accepted"], result["errors"]


def test_self_reported_body_delta_is_rejected(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    baseline = tex.with_name("same-body.tex")
    baseline.write_text(tex.read_text(encoding="utf-8"), encoding="utf-8")
    path = tmp_path / "manifest.json"
    manifest = MODULE._new_manifest(tex, pdf, baseline)
    _fill(manifest)
    manifest["artifact_delta"].update({
        "baseline_tex_path": str(baseline.resolve()),
        "baseline_tex_sha256": MODULE.WHOLE._sha256(baseline),
        "body_changed": True,
    })
    manifest["stage"] = "final"
    manifest["claim_scope"] = "author_repaired_and_regressed_independent_reader_pending"
    _fill_final_regressions(manifest)
    MODULE._write_json(path, manifest)
    result = MODULE.validate_manifest(path)
    assert not result["accepted"]
    assert any("body-change flag" in error for error in result["errors"])


def test_support_rollup_must_link_to_actual_argument_ancestor(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    path = tmp_path / "manifest.json"
    manifest = MODULE._new_manifest(tex, pdf)
    _fill(manifest)
    support = next(iter(manifest["reviews"]["supports"].values()))
    support["parent_argument_id"] = "document"
    MODULE._write_json(path, manifest)
    result = MODULE.validate_manifest(path)
    assert not result["accepted"]
    assert any("actual argument-section ancestor" in error for error in result["errors"])


def test_cumulative_regression_schedule_cannot_be_replaced_by_arbitrary_row(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    baseline = _baseline(tex)
    path = tmp_path / "manifest.json"
    manifest = MODULE._new_manifest(tex, pdf, baseline)
    _fill(manifest)
    manifest["artifact_delta"].update({
        "baseline_tex_path": str(baseline.resolve()),
        "baseline_tex_sha256": MODULE.WHOLE._sha256(baseline),
    })
    manifest["stage"] = "final"
    manifest["claim_scope"] = "author_repaired_and_regressed_independent_reader_pending"
    _fill_final_regressions(manifest)
    manifest["regressions"]["cumulative"] = [
        dict(manifest["regressions"]["document"], part_ids=[])
    ]
    MODULE._write_json(path, manifest)
    result = MODULE.validate_manifest(path)
    assert not result["accepted"]
    assert any("exact ordered prefix" in error for error in result["errors"])


def test_brief_reports_unresolved_semantic_work(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    manifest = MODULE._new_manifest(tex, pdf)
    brief = MODULE._brief(manifest)
    assert "Unresolved Obligations" in brief
    assert "Equation classifications remaining: 1" in brief
    assert "Bound baseline body delta present: False" in brief


def test_malformed_final_rows_fail_closed_without_exception(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    baseline = _baseline(tex)
    path = tmp_path / "manifest.json"
    manifest = MODULE._new_manifest(tex, pdf, baseline)
    _fill(manifest)
    manifest["stage"] = "final"
    manifest["claim_scope"] = "author_repaired_and_regressed_independent_reader_pending"
    manifest["reviews"]["equations"][next(iter(manifest["reviews"]["equations"]))] = None
    manifest["regressions"]["parts"] = [None]
    manifest["regressions"]["cumulative"] = [None]
    manifest["regressions"]["document"] = None
    MODULE._write_json(path, manifest)
    result = MODULE.validate_manifest(path)
    assert not result["accepted"]
    assert any("must be an object" in error for error in result["errors"])


def test_program_source_has_no_fixture_topic_vocabulary() -> None:
    source = SCRIPT.read_text(encoding="utf-8").lower()
    for term in ("industry", "dsge", "procurement", "fiscal", "m16", "m17", "part vi"):
        assert term not in source
