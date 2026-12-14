import importlib.util
import json
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "scholarly_authoring_program.py"
SPEC = importlib.util.spec_from_file_location("scholarly_authoring_program", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def _fixture(tmp_path: Path) -> tuple[Path, Path, Path]:
    tex = tmp_path / "doc.tex"
    tex.write_text(
        "\\documentclass{article}\n\\begin{document}\n"
        "\\part{Argument}\n\\section{Mechanism}\n\\subsection{Detail}\n"
        "Before before.\\begin{equation}x=y\\label{eq:key}\\end{equation}\n"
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
    baseline = tmp_path / "baseline.tex"
    baseline.write_text(tex.read_text(encoding="utf-8"), encoding="utf-8")
    return tex, pdf, baseline


def test_frontier_locks_to_earliest_unresolved_obligation(tmp_path: Path) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    manifest = MODULE.HIER._new_manifest(tex, pdf, baseline)
    packet = MODULE.frontier(manifest)
    assert packet["status"] == "frontier_open"
    assert packet["next"]["obligation"] == "document_contract"
    assert packet["next"]["field"] == "target_reader"
    assert packet["next"]["context"]["active"]["id"] == "document"
    assert packet["no_edit_diagnosis_boundary"] is True


def test_frontier_context_contains_parent_and_adjacent_units(tmp_path: Path) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    manifest = MODULE.HIER._new_manifest(tex, pdf, baseline)
    argument = next(node for node in manifest["inventory"]["nodes"] if node["node_class"] == "argument_section")
    context = MODULE._context(manifest, argument["id"])
    assert context["active"]["id"] == argument["id"]
    assert context["parent"]["node_class"] == "part"
    assert context["following_argument"] is None

    equation = next(node for node in manifest["inventory"]["nodes"] if node["node_class"] == "equation")
    equation_context = MODULE._context(manifest, equation["id"])
    assert equation_context["active"]["id"] == equation["id"]
    assert equation_context["following_argument"] is None


def test_delta_rejects_deleted_source_lines_and_equation_changes(tmp_path: Path) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    candidate = tmp_path / "candidate.tex"
    candidate.write_text(tex.read_text(encoding="utf-8").replace("x=y", "x=y+1").replace("Before before.\n", ""), encoding="utf-8")
    result = MODULE.delta(baseline, candidate)
    assert result["body_changed"] is True
    assert result["deleted_body_lines"] > 0
    assert result["equation_blocks_changed"] is True
    assert result["content_preservation_status"] == "hard_technical_change_requires_review"


def test_delta_allows_prose_recomposition_as_explicit_review(tmp_path: Path) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    candidate = tmp_path / "candidate.tex"
    candidate.write_text(
        tex.read_text(encoding="utf-8").replace("Before before.", "A teaching bridge."),
        encoding="utf-8",
    )
    result = MODULE.delta(baseline, candidate)
    assert result["deleted_body_lines"] > 0
    assert result["equation_blocks_changed"] is False
    assert result["content_preservation_status"] == "prose_recomposition_requires_semantic_review"


def test_delta_protects_bracket_display_math(tmp_path: Path) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    baseline.write_text(
        baseline.read_text(encoding="utf-8").replace(
            "\\begin{equation}x=y\\label{eq:key}\\end{equation}",
            "\\[x=y\\]",
        ),
        encoding="utf-8",
    )
    candidate = tmp_path / "candidate.tex"
    candidate.write_text(
        baseline.read_text(encoding="utf-8").replace("\\[x=y\\]", "\\[x=y+1\\]"),
        encoding="utf-8",
    )
    result = MODULE.delta(baseline, candidate)
    assert result["equation_blocks_changed"] is True


def test_invalid_nonempty_disposition_remains_on_frontier(tmp_path: Path) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    manifest = MODULE.HIER._new_manifest(tex, pdf, baseline)
    for field in MODULE.HIER.DOCUMENT_FIELDS:
        manifest["contract"][field] = "A substantive document-level scholarly judgment."
        manifest["reviews"]["document"][field] = "A substantive document-level scholarly judgment."
    part_id, row = next(iter(manifest["reviews"]["parts"].items()))
    for field in MODULE.HIER.PART_FIELDS:
        row[field] = "A substantive Part-level scholarly judgment."
    row["density_disposition"] = "invented_status"
    obligations = MODULE._review_order(manifest)
    assert ("part", "density_disposition", part_id) in obligations


def test_surface_reports_candidates_without_certifying_readability(tmp_path: Path) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    result = MODULE.surface(tex, pdf)
    assert result["candidates"]
    assert result["disposition_required"] is True
    assert result["readability_certified"] is False


def test_program_source_has_no_fixture_vocabulary() -> None:
    source = SCRIPT.read_text(encoding="utf-8").lower()
    for term in ("industry", "dsge", "procurement", "fiscal", "m16", "m17", "part vi"):
        assert term not in source


def test_reviewed_technical_and_bibliography_changes_are_required_and_accepted(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    tex, pdf, baseline = _fixture(tmp_path)
    baseline.write_text(
        baseline.read_text(encoding="utf-8").replace(
            "\\end{document}",
            "\\begin{thebibliography}{1}\\bibitem{a} A.\\end{thebibliography}\\end{document}",
        ),
        encoding="utf-8",
    )
    candidate = tmp_path / "candidate.tex"
    candidate.write_text(
        baseline.read_text(encoding="utf-8")
        .replace("x=y", "x=y+1")
        .replace("\\bibitem{a} A.", "\\bibitem{a} A.\\bibitem{b} B."),
        encoding="utf-8",
    )
    manifest = {
        "document": {
            "tex_path": str(candidate.resolve()),
            "tex_sha256": MODULE.WHOLE._sha256(candidate),
        },
        "artifact_delta": {
            "content_preservation_review": "The changed equation and added source retain the complete reader-facing argument.",
        },
    }
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    monkeypatch.setattr(MODULE.HIER, "validate_manifest", lambda _: {"accepted": True, "errors": []})
    monkeypatch.setattr(MODULE, "_review_order", lambda _: [])

    missing_review = MODULE.validate(manifest_path, baseline, candidate)
    assert not missing_review["accepted"]
    assert any("technical-change review required" in error for error in missing_review["errors"])
    assert any("bibliography-change review required" in error for error in missing_review["errors"])

    manifest["artifact_delta"].update({
        "technical_change_review": "The equation correction was checked against its stated notation, timing, and claim target.",
        "bibliography_change_review": "The added source was inspected and its authority remains limited to the cited foundation role.",
    })
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    reviewed = MODULE.validate(manifest_path, baseline, candidate)
    assert reviewed["accepted"], reviewed["errors"]
