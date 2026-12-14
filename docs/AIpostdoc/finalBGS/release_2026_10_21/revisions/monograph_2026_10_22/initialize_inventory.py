"""Invoke existing inventories with this document's TeX path/title conventions.

This adapter leaves the shared audit scripts unchanged. It records inventory
only; empty review fields deliberately remain empty.
"""
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
RELEASE = HERE.parents[1]
ROOT = RELEASE.parents[3]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


whole = load("bgs_whole", ROOT / "scripts/scholarly_whole_document_audit.py")
hierarchy = load("bgs_hierarchy", ROOT / "scripts/scholarly_hierarchical_readability.py")
resolve = whole._resolve_include
match = whole._toc_title_matches
toc_rows = whole._toc_rows
aux_pages = whole._aux_label_pages


def resolve_input(parent, raw):
    candidate = resolve(parent, raw)
    return candidate if candidate.exists() else resolve(RELEASE.parent, raw)


def match_title(source, target):
    # Hyperref's plain optional title and the printed mathematical title have
    # the same words. The audit tool otherwise rejects e.g. Tobin's q vs $q$.
    return match(source, target) or match(source.replace("$", ""), target.replace("$", ""))


whole._resolve_include = resolve_input
whole._toc_title_matches = match_title
hierarchy.WHOLE = whole
tex = RELEASE / "bgs_release_candidate_2026_10_21.tex"
frozen = RELEASE / "build_evidence/integrated_v16"
whole._toc_rows = lambda path: toc_rows(frozen / path.name)
whole._aux_label_pages = lambda path, **kw: aux_pages(frozen / path.name, **kw)
pdf = frozen / "bgs_release_candidate_2026_10_21.pdf"
ledger = whole._new_ledger(tex, pdf, frozen / "bgs_release_candidate_2026_10_21.synctex.gz")
ledger["inventory_resolution_note"] = (
    "Existing module, with missing qualified includes resolved from the actual "
    "TeX compilation directory, and dollar delimiters ignored when matching "
    "plain optional headings to printed mathematical headings. TOC and AUX "
    "are read from the frozen v16 build beside the PDF. No review "
    "verdict inferred from inventory. See initialize_inventory.py."
)
ledger["reader_contract"] = {
    "target_reader": "Junior macro-finance researcher with calculus, probability and basic macroeconomics",
    "document_purpose": "Teach the economic mechanism, source reconstruction, solution and evidence cumulatively",
    "whole_document_question": "What economic effect can the released BGS QE results support, under which definitions and solution checks?",
    "answer_target": "Reconstruct economic and inferential links with local prerequisites and deliberate reminders",
    "claim_boundary": "Human feedback rejects v16 pedagogy; inventory and machine checks are not acceptance",
}
whole._write_json(HERE / "diagnosis_ledger.json", ledger)
manifest = hierarchy._new_manifest(tex, pdf, frozen / tex.name)
hierarchy._write_json(HERE / "hierarchical_inventory.json", manifest)
print(json.dumps({
    "units": len(ledger["inventory"]["units"]),
    "equations": len(ledger["inventory"]["equations"]),
    "pages": ledger["document"]["pdf_pages"],
    "claim_scope": "not_reviewed",
}))
