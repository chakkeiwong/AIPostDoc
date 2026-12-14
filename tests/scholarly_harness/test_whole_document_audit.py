import importlib.util
import gzip
import json
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "scholarly_whole_document_audit.py"
SPEC = importlib.util.spec_from_file_location("scholarly_whole_document_audit", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def _png(path: Path) -> None:
    import struct
    import zlib

    width = height = 1000
    raw = b"".join(b"\x00" + b"\xff\xff\xff" * width for _ in range(height))
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def _fixture(tmp_path: Path) -> tuple[Path, Path]:
    tex = tmp_path / "document.tex"
    tex.write_text(
        "\\documentclass{article}\n\\begin{document}\n"
        "\\part{Mechanism}\n\\section{Question}\n\\subsection{Evidence}\n"
        "Text.\\begin{equation}x=y\\label{eq:key}\\end{equation}\n"
        "More detail.\n\\[\nz=w\\label{eq:display}\n\\]\n\\end{document}\n",
        encoding="utf-8",
    )
    tex.with_suffix(".toc").write_text(
        "\\contentsline {part}{I Mechanism}{1}{part.1}%\n"
        "\\contentsline {section}{1 Question}{1}{section.1}%\n"
        "\\contentsline {subsection}{1.1 Evidence}{1}{subsection.1.1}%\n",
        encoding="utf-8",
    )
    tex.with_suffix(".aux").write_text(
        "\\newlabel{eq:key}{{1}{1}}\n\\newlabel{eq:display}{{2}{1}}\n",
        encoding="utf-8",
    )
    pdf = tmp_path / "document.pdf"
    pdf.write_bytes(b"%PDF-1.4\n1 0 obj <</Type /Page>> endobj\n%%EOF")
    return tex, pdf


def _complete_diagnosis(tmp_path: Path) -> tuple[Path, dict]:
    tex, pdf = _fixture(tmp_path)
    ledger = MODULE._new_ledger(tex, pdf)
    ledger["claim_scope"] = "diagnosis_complete"
    ledger["reader_contract"] = {key: "substantive contract" for key in ledger["reader_contract"]}
    text = tmp_path / "page.txt"
    text.write_text("Rendered scholarly content.", encoding="utf-8")
    image = tmp_path / "page.png"
    _png(image)
    ledger["sequential_read"] = {
        "reader_role": "author",
        "reading_mode": "normal_resolution_sequential",
        "segments": [{
            "pages": [1],
            "entry_belief": "The reader initially believes direct exposure predicts the response.",
            "open_question": "Why can two equally exposed firms respond with opposite signs?",
            "belief_update": "The evidence shows that relative prices reverse one firm's quantity response.",
            "exit_state": "The reader now treats exposure as incidence rather than behavior.",
            "next_question": "Which price-setting assumption generates the observed sign reversal?",
            "text_evidence_path": str(text),
            "rendered_pages": [{"page": 1, "path": str(image)}],
            "findings": [],
        }],
    }
    for review in ledger["unit_reviews"].values():
        review.update({
            "review_state": "continuously_read",
            "entry_belief": "The reader enters believing the exposure matrix determines quantities.",
            "open_question": "Which omitted adjustment margin can reverse the quantity response?",
            "parent_contribution": "This unit separates accounting incidence from the behavioral price response.",
            "belief_update": "Relative-price adjustment makes equal exposure compatible with opposite quantities.",
            "exit_question": "Does the sign reversal survive alternative nominal adjustment rules?",
            "page_evidence": [1],
            "anti_local_tests": {
                name: {
                    "verdict": "pass",
                    "rationale": f"The {name} test preserves the exposure-to-price argument sequence.",
                    "evidence_anchor": "page 1, paragraph beginning 'Relative prices'",
                }
                for name in MODULE.ANTI_LOCAL_TESTS
            },
            "finding_ids": [],
        })
    for review in ledger["prose_reviews"].values():
        review.update({
            "review_state": "continuously_read",
            "preceding_result": "The preceding passage establishes the household exposure comparison.",
            "open_question": "Can relative prices reverse the quantity response under equal exposure?",
            "distinct_contribution": "This block introduces the behavioral price margin omitted from incidence accounting.",
            "belief_update": "The reader now sees that equal exposure need not imply equal quantities.",
            "why_next_follows": "The next passage must test whether the reversal survives another adjustment rule.",
            "continuity_verdict": "pass",
            "page_evidence": [1],
            "finding_ids": [],
        })
    for review in ledger["equation_reviews"].values():
        review.update({
            "review_state": "continuously_read",
            "classification": "mechanism_bearing",
            **{
                field: f"The {field.replace('_', ' ')} is checked against the relative-price argument on page 1."
                for field in MODULE.MECHANISM_EQUATION_FIELDS
            },
        })
    ledger["global_audits"] = {
        name: {"status": "pass", "evidence_anchor": "page 1", "finding_ids": []}
        for name in MODULE.GLOBAL_AUDITS
    }
    path = tmp_path / "ledger.json"
    MODULE._write_json(path, ledger)
    return path, ledger


def test_complete_diagnosis_is_only_process_evidence(tmp_path: Path) -> None:
    path, _ = _complete_diagnosis(tmp_path)
    result = MODULE.validate_ledger(path)
    assert result["accepted"], result["errors"]
    assert result["certification"] == "process_evidence_complete_not_readability_certified"


def test_source_tree_hash_changes_when_included_body_changes(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    included = tmp_path / "included.tex"
    included.write_text("Included reader-facing sentence.\n", encoding="utf-8")
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "\\begin{document}", "\\begin{document}\n\\input{included}"
        ),
        encoding="utf-8",
    )
    wrapper_hash = MODULE._sha256(tex)
    before = MODULE._source_tree_sha256(tex)
    included.write_text("Repaired reader-facing sentence.\n", encoding="utf-8")
    assert MODULE._sha256(tex) == wrapper_hash
    assert MODULE._source_tree_sha256(tex) != before


def test_missing_prose_review_fails_closed(tmp_path: Path) -> None:
    path, ledger = _complete_diagnosis(tmp_path)
    ledger["prose_reviews"].pop(next(iter(ledger["prose_reviews"])))
    MODULE._write_json(path, ledger)
    result = MODULE.validate_ledger(path)
    assert not result["accepted"]
    assert any("prose review coverage" in error for error in result["errors"])


def test_inventory_includes_bracketed_display_math(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    inventory = MODULE._inventory(tex, pdf)
    assert len(inventory["equations"]) == 2
    assert {row["label"] for row in inventory["equations"]} == {"eq:key", "eq:display"}


def test_synctex_pages_bind_prose_and_inline_recalls(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "Text.\\begin{equation}",
            "Text.\\BGSVisualRecall{P001}{Question}{Answer}.\\begin{equation}",
        ),
        encoding="utf-8",
    )
    synctex = tmp_path / "document.synctex.gz"
    raw = """SyncTeX Version:1
Input:1:/tmp/document.tex
{1
(1,3:100:100:10,10,0
)
!1
"""
    with gzip.open(synctex, "wt", encoding="utf-8") as handle:
        handle.write(raw)
    inventory = MODULE._inventory(tex, pdf, synctex)
    recalls = [row for row in inventory["prose"] if row["kind"] == "visual_recall"]
    assert len(recalls) == 1
    assert recalls[0]["page_hint"] == 1


def test_aux_arabic_pages_include_long_document_frontmatter_offset(tmp_path: Path) -> None:
    aux = tmp_path / "document.aux"
    aux.write_text("\\newlabel{eq:key}{{1}{31}}\n", encoding="utf-8")
    assert MODULE._aux_label_pages(aux, pdf_page_count=531)["eq:key"] == 49


def test_inventory_emits_each_labeled_align_row(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "Text.\\begin{equation}x=y\\label{eq:key}\\end{equation}",
            "Text.\\begin{align}x&=y\\label{eq:key}\\\\ z&=w\\label{eq:second}\\end{align}",
        ),
        encoding="utf-8",
    )
    tex.with_suffix(".aux").write_text(
        "\\newlabel{eq:key}{{1}{1}}\n\\newlabel{eq:second}{{2}{1}}\n"
        "\\newlabel{eq:display}{{3}{1}}\n",
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    assert [row["label"] for row in inventory["equations"]] == [
        "eq:key",
        "eq:second",
        "eq:display",
    ]
    rows = [row for row in inventory["equations"] if row["label"] in {"eq:key", "eq:second"}]
    assert {row["display_label_index"] for row in rows} == {1, 2}
    assert {row["display_label_count"] for row in rows} == {2}


def test_inventory_emits_immediate_trailing_equation_labels(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "Text.\\begin{equation}x=y\\label{eq:key}\\end{equation}",
            "Text.\\begin{equation}x=y\\label{eq:key}\\end{equation}\n"
            "\\label{eq:alias}\n",
        ),
        encoding="utf-8",
    )
    tex.with_suffix(".aux").write_text(
        "\\newlabel{eq:key}{{1}{1}}\n\\newlabel{eq:alias}{{1}{1}}\n"
        "\\newlabel{eq:display}{{2}{1}}\n",
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    assert [row["label"] for row in inventory["equations"]] == ["eq:key", "eq:alias", "eq:display"]
    assert inventory["equations"][1]["trailing_label"] is True


def test_inventory_preserves_chapter_as_child_of_part(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "\\part{Mechanism}\n\\section{Question}",
            "\\part{Mechanism}\n\\chapter{Chapter route}\n\\section{Question}",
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
    inventory = MODULE._inventory(tex, pdf)
    chapter = next(row for row in inventory["units"] if row["kind"] == "chapter")
    part = next(row for row in inventory["units"] if row["kind"] == "part")
    assert chapter["parent_id"] == part["id"]


def test_inventory_preserves_visible_paragraph_heading(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "\\subsection{Evidence}",
            "\\subsection{Evidence}\n\\paragraph{Local turn.}",
        ),
        encoding="utf-8",
    )
    tex.with_suffix(".toc").write_text(
        tex.with_suffix(".toc").read_text(encoding="utf-8")
        + "\\contentsline {paragraph}{Local turn.}{1}{section*.1}%\n",
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    paragraph = next(row for row in inventory["units"] if row["kind"] == "paragraph")
    subsection = next(row for row in inventory["units"] if row["kind"] == "subsection")
    assert paragraph["parent_id"] == subsection["id"]


def test_inventory_keeps_starred_heading_absent_from_toc(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "\\section{Question}",
            "\\section{Question}\n\\subsection*{Visible local turn}",
        ),
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    local = next(row for row in inventory["units"] if row["title"] == "Visible local turn")
    section = next(row for row in inventory["units"] if row["kind"] == "section")
    assert local["starred"] is True
    assert local["parent_id"] == section["id"]


def test_prose_inventory_excludes_preamble_title_text(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    inventory = MODULE._inventory(tex, pdf)
    assert all("Mechanism" not in row["text_witness"] for row in inventory["prose"])


def test_inline_math_environment_does_not_suppress_later_include_prose(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    include = tmp_path / "continuation.tex"
    include.write_text(
        "\nThis paragraph follows an inline matrix environment and must remain inventoried.\n\n",
        encoding="utf-8",
    )
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "More detail.",
            "More detail.\n"
            "\\[\n"
            "\\begin{bmatrix}1&2\\\\-2&1\\end{bmatrix}.\n"
            "\\]\n"
            "\\input{continuation}",
        ),
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    assert any(
        row["source_path"].endswith("continuation.tex")
        and "must remain inventoried" in row["text_witness"]
        for row in inventory["prose"]
    )


def test_undefined_route_flag_does_not_leak_into_later_include(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    include = tmp_path / "branch.tex"
    include.write_text(
        "\\ifdefined\\firstbranch\n"
        "\\section{First route}\n"
        "\\begin{equation}a=b\\label{eq:first}\\end{equation}\n"
        "\\fi\n"
        "\\ifdefined\\secondbranch\n"
        "\\section{Second route}\n"
        "\\begin{equation}c=d\\label{eq:second}\\end{equation}\n"
        "\\fi\n",
        encoding="utf-8",
    )
    tex.write_text(
        "\\documentclass{article}\n\\begin{document}\n"
        "\\part{Mechanism}\n"
        "\\def\\firstbranch{1}\n\\input{branch}\n\\let\\firstbranch\\undefined\n"
        "\\def\\secondbranch{1}\n\\input{branch}\n\\let\\secondbranch\\undefined\n"
        "\\end{document}\n",
        encoding="utf-8",
    )
    tex.with_suffix(".toc").write_text(
        "\\contentsline {part}{I Mechanism}{1}{part.1}%\n"
        "\\contentsline {section}{1 First route}{1}{section.1}%\n"
        "\\contentsline {section}{2 Second route}{1}{section.2}%\n",
        encoding="utf-8",
    )
    tex.with_suffix(".aux").write_text(
        "\\newlabel{eq:first}{{1}{1}}\n\\newlabel{eq:second}{{2}{1}}\n",
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    assert [row["label"] for row in inventory["equations"]] == ["eq:first", "eq:second"]


def test_inventory_preserves_starred_heading_parents_absent_from_toc(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        "\\documentclass{article}\n\\begin{document}\n"
        "\\part{Mechanism}\n\\chapter*{Archive branch}\n"
        "\\begin{equation}a=b\\label{eq:hidden}\\end{equation}\n"
        "\\section{Visible question}\n"
        "Visible text.\\begin{equation}x=y\\label{eq:visible}\\end{equation}\n"
        "\\end{document}\n",
        encoding="utf-8",
    )
    tex.with_suffix(".toc").write_text(
        "\\contentsline {part}{I Mechanism}{1}{part.1}%\n"
        "\\contentsline {section}{1 Visible question}{1}{section.1}%\n",
        encoding="utf-8",
    )
    tex.with_suffix(".aux").write_text(
        "\\newlabel{eq:hidden}{{1}{1}}\n\\newlabel{eq:visible}{{2}{1}}\n",
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    visible_ids = {row["id"] for row in inventory["units"]}
    part = next(row for row in inventory["units"] if row["kind"] == "part")
    archive = next(row for row in inventory["units"] if row["title"] == "Archive branch")
    section = next(row for row in inventory["units"] if row["kind"] == "section")
    hidden_equation = next(row for row in inventory["equations"] if row["label"] == "eq:hidden")
    visible_equation = next(row for row in inventory["equations"] if row["label"] == "eq:visible")
    assert archive["starred"] is True
    assert archive["parent_id"] == part["id"]
    assert section["parent_id"] == archive["id"]
    assert hidden_equation["parent_id"] == archive["id"]
    assert visible_equation["parent_id"] == section["id"]
    assert all(row["parent_id"] in visible_ids | {"document"} for row in inventory["units"])
    assert all(row["parent_id"] in visible_ids | {"document"} for row in inventory["equations"])


def test_repeated_unlabeled_displays_receive_unique_ids(tmp_path: Path) -> None:
    tex, pdf = _fixture(tmp_path)
    tex.write_text(
        tex.read_text(encoding="utf-8").replace(
            "More detail.\n\\[\nz=w\\label{eq:display}\n\\]\n",
            "More detail.\n\\[\nz=w\n\\]\n\\[\nz=w\n\\]\n",
        ),
        encoding="utf-8",
    )
    inventory = MODULE._inventory(tex, pdf)
    equation_ids = [row["id"] for row in inventory["equations"]]
    assert len(equation_ids) == 3
    assert len(set(equation_ids)) == 3


@pytest.mark.parametrize("mutation, expected", [
    ("skip_page", "every PDF page"),
    ("skip_unit", "unit review coverage"),
    ("skip_equation", "equation review coverage"),
    ("fake_image", "missing or empty"),
])
def test_exhaustive_evidence_gaps_are_rejected(tmp_path: Path, mutation: str, expected: str) -> None:
    path, ledger = _complete_diagnosis(tmp_path)
    if mutation == "skip_page":
        ledger["sequential_read"]["segments"] = []
    elif mutation == "skip_unit":
        ledger["unit_reviews"].pop(next(iter(ledger["unit_reviews"])))
    elif mutation == "skip_equation":
        ledger["equation_reviews"].pop(next(iter(ledger["equation_reviews"])))
    else:
        ledger["sequential_read"]["segments"][0]["rendered_pages"][0]["path"] = str(tmp_path / "absent.png")
    MODULE._write_json(path, ledger)
    result = MODULE.validate_ledger(path)
    assert not result["accepted"]
    assert any(expected in error for error in result["errors"])


def test_contact_sheet_cannot_be_called_continuous_read(tmp_path: Path) -> None:
    path, ledger = _complete_diagnosis(tmp_path)
    ledger["sequential_read"]["reading_mode"] = "contact_sheet_overview"
    MODULE._write_json(path, ledger)
    result = MODULE.validate_ledger(path)
    assert not result["accepted"]
    assert any("contact-sheet" in error for error in result["errors"])


def test_author_cannot_claim_independent_reader(tmp_path: Path) -> None:
    path, ledger = _complete_diagnosis(tmp_path)
    ledger["stage"] = "final"
    ledger["claim_scope"] = "independent_reader_complete_pi_pending"
    ledger["independent_reader"] = {
        "reviewer_role": "author",
        "verdict": "pass",
        "evidence_anchor": "self assessment",
    }
    MODULE._write_json(path, ledger)
    result = MODULE.validate_ledger(path)
    assert not result["accepted"]
    assert any("author self-review" in error for error in result["errors"])


def test_title_substitution_templates_are_rejected(tmp_path: Path) -> None:
    path, ledger = _complete_diagnosis(tmp_path)
    for node_id, review in ledger["unit_reviews"].items():
        title = next(row["title"] for row in ledger["inventory"]["units"] if row["id"] == node_id)
        review["entry_belief"] = (
            f"The reader arrives at {title} after the preceding argument unit and its stated open question."
        )
    MODULE._write_json(path, ledger)
    result = MODULE.validate_ledger(path)
    assert not result["accepted"]
    assert any("title-substitution" in error for error in result["errors"])


def test_anti_local_verdict_requires_reasoning(tmp_path: Path) -> None:
    path, ledger = _complete_diagnosis(tmp_path)
    review = next(iter(ledger["unit_reviews"].values()))
    review["anti_local_tests"]["swap"]["rationale"] = ""
    MODULE._write_json(path, ledger)
    result = MODULE.validate_ledger(path)
    assert not result["accepted"]
    assert any("swap.rationale" in error for error in result["errors"])


def test_v1_ledger_cannot_satisfy_v2_evidence_contract(tmp_path: Path) -> None:
    path, ledger = _complete_diagnosis(tmp_path)
    ledger["schema_version"] = "scholarly_whole_document_audit.v1"
    MODULE._write_json(path, ledger)
    result = MODULE.validate_ledger(path)
    assert not result["accepted"]
    assert "unsupported schema version" in result["errors"]
