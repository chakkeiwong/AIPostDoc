"""Check this editorial revision against v105; this is not reader acceptance."""
from collections import Counter
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil

import fitz

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--version", required=True, type=int)
args = parser.parse_args()
out = Path(__file__).resolve().parent
release = out.parents[1]
baseline = release / "build_evidence/recurrence_exec_v105"
build = release / f"build_evidence/recurrence_exec_v{args.version}"
stem = "bgs_release_candidate_2026_10_21"
manifest = json.loads((build / "manifest.json").read_text())
display = re.compile(
    r"\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?|displaymath)\}.*?\\end\{\1\}|\\\[.*?\\\]",
    re.S,
)
labels = lambda s: re.findall(r"\\label\{[^}]+\}", s)
cites = lambda s: re.findall(r"\\cite\w*(?:\[[^]]*\])?\{[^}]+\}", s)
decimals = lambda s: Counter(re.findall(r"(?<![A-Za-z0-9.])\d+\.\d+(?![A-Za-z0-9.])", s))
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
checks = []
for previous in sorted((baseline / "source").glob("*.tex")):
    current = build / "source" / previous.name
    a, b = previous.read_text(), current.read_text()
    if a == b:
        continue
    old_displays = [m.group() for m in display.finditer(a)]
    new_displays = [m.group() for m in display.finditer(b)]
    checks.append({
        "file": previous.name,
        "display_count": len(old_displays),
        "displays_exact": old_displays == new_displays,
        "labels_same": labels(a) == labels(b),
        "removed_citations": list((Counter(cites(a)) - Counter(cites(b))).elements()),
        "removed_decimal_tokens": dict(decimals(a) - decimals(b)),
    })

pdf = build / f"{stem}.pdf"
doc = fitz.open(pdf)
links, invalid_links = [], []
for page in doc:
    for link in page.get_links():
        if link["kind"] in (fitz.LINK_GOTO, fitz.LINK_NAMED):
            links.append(link)
            if not 0 <= link.get("page", -1) < len(doc):
                invalid_links.append({"page": page.number + 1, "destination": repr(link)})
toc = doc.get_toc()
log = (build / f"{stem}.log").read_text()
source_mismatches = [name for name, h in manifest["source_hashes"].items()
                     if digest(release / name) != h or digest(build / name) != h]
compiled = {}
for line in (build / f"{stem}.fls").read_text().splitlines():
    if not line.startswith("INPUT "):
        continue
    p = Path(line[6:])
    if not p.is_absolute():
        p = Path(manifest["cwd"]) / p
    p = p.resolve()
    if not p.is_relative_to(release) or not p.is_file():
        continue
    name = str(p.relative_to(release))
    if name.startswith("build_evidence/"):
        continue
    compiled[name] = digest(p)
    if name.startswith("figures/"):
        frozen = build / name
        frozen.parent.mkdir(parents=True, exist_ok=True)
        if frozen.exists():
            assert digest(frozen) == digest(p), name
        else:
            shutil.copy2(p, frozen)
(build / "compiled_input_hashes.json").write_text(json.dumps(compiled, indent=2) + "\n")

notes = (release / "source/reader_reference_notes.tex").read_text()
defined = set(re.findall(r"bgsrecorddesc(D\d+[A-Z]?)", notes))
used = set()
for name in compiled:
    if name.endswith(".tex"):
        used.update(re.findall(r"\\BGSRecord\{(D\d+[A-Z]?)\}", (release / name).read_text()))

review_targets = {}
targets = {
    "chapter14": "Chapter 14\n",
    "wage_demand_C20": "The labor-demand constraint is equation (C.20)",
    "chapter17": "Chapter 17\n",
    "chapter18": "Chapter 18\n",
    "chapter19": "Chapter 19\n",
    "ridge_experiment": "Short sampling runs",
    "technical_history": "Chapter 27\n",
    "historical_provenance": "Locating The Historical Numerical Evidence",
    "split_sample": "The split-sample comparison",
    "duration_figure": "Returned lower-bound duration indices, including search failures",
    "referenceA": "Reference A: BGS Notation",
    "referenceC": "Here RC means",
}
for key, phrase in targets.items():
    review_targets[key] = [p.number + 1 for p in doc if phrase in p.get_text()]
image_dir = Path(f"/tmp/bgs_reader_reference_review/v{args.version}")
image_dir.mkdir(parents=True, exist_ok=True)
pages = {n for found in review_targets.values() for n in found}
pages.update([2, 8, 9, 10])
for n in sorted(pages):
    doc[n - 1].get_pixmap(dpi=115).save(image_dir / f"p{n:03}.png")

result = {
    "candidate": f"v{args.version}", "baseline": "v105", "pages": len(doc),
    "pdf_sha256": digest(pdf), "changed_existing_sources": checks,
    "all_existing_display_sequences_identical": all(r["displays_exact"] for r in checks),
    "all_existing_labels_identical": all(r["labels_same"] for r in checks),
    "all_old_citations_retained": all(not r["removed_citations"] for r in checks),
    "all_decimal_tokens_retained": all(not r["removed_decimal_tokens"] for r in checks),
    "internal_links": len(links), "invalid_internal_links": invalid_links,
    "outline_entries": len(toc), "invalid_outlines": [t for t in toc if not 1 <= t[2] <= len(doc)],
    "latex_warnings": len(re.findall(r"LaTeX Warning:", log)),
    "overfull_boxes": len(re.findall(r"Overfull \\[hv]box", log)),
    "underfull_boxes": len(re.findall(r"Underfull \\[hv]box", log)),
    "source_mismatches": source_mismatches,
    "compiled_project_inputs": len(compiled),
    "undefined_local_record_descriptions": sorted(used - defined),
    "rendered_review_targets": review_targets,
    "scope_limit": "Source preservation and PDF structure only; not semantic or human acceptance.",
}
(out / f"v{args.version}_verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "changed_existing_sources"}, indent=2))
assert result["all_existing_display_sequences_identical"]
assert result["all_existing_labels_identical"] and result["all_old_citations_retained"]
assert result["all_decimal_tokens_retained"]
assert not invalid_links and not result["invalid_outlines"] and not source_mismatches
assert not result["latex_warnings"] and not result["overfull_boxes"]
assert not result["undefined_local_record_descriptions"]
