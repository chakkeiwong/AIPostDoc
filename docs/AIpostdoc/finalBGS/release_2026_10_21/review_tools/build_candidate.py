#!/usr/bin/env python3
"""Build and preserve one version of the document for review; no acceptance verdict."""
import argparse
import hashlib
import json
import shutil
import subprocess
import time
from pathlib import Path

import fitz


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True)
    args = parser.parse_args()
    if not args.tag.replace("_", "").isalnum():
        parser.error("tag must contain only letters, digits and underscores")
    release = Path(__file__).resolve().parents[1]
    base = release.parent
    out = Path("/tmp/bgs_release_2026_10_21") / args.tag
    frozen = release / "build_evidence" / args.tag
    if frozen.exists():
        parser.error("review version already exists; choose a new tag")
    out.mkdir(parents=True, exist_ok=True)
    wrapper = "bgs_release_candidate_2026_10_21"
    inputs = sorted(release.glob("source/*.tex")) + [release / (wrapper + ".tex")]
    hashes = {str(p.relative_to(release)): sha256(p) for p in inputs}
    figures = sorted((release / 'figures/language_2026_10_25').glob('*.png'))
    figure_hashes = {str(p.relative_to(release)): sha256(p) for p in figures}
    command = ["latexmk", "-pdf", "-synctex=1", "-interaction=nonstopmode",
               "-halt-on-error", f"-outdir={out}",
               str((release / (wrapper + ".tex")).relative_to(base))]
    start = time.monotonic()
    with (out / "console.log").open("w") as log:
        code = subprocess.run(command, cwd=base, stdout=log, stderr=subprocess.STDOUT).returncode
    record = {"command": command, "cwd": str(base), "exit_code": code,
              "wall_seconds": time.monotonic() - start, "source_hashes": hashes,
              "figure_hashes": figure_hashes,
              "figures_unchanged_during_build": all(
                  sha256(p) == figure_hashes[str(p.relative_to(release))] for p in figures),
              "source_unchanged_during_build": all(
                  sha256(p) == hashes[str(p.relative_to(release))] for p in inputs)}
    (out / "build_record.json").write_text(json.dumps(record, indent=2) + "\n")
    if code or not record["source_unchanged_during_build"] or not record["figures_unchanged_during_build"]:
        print(json.dumps(record, indent=2))
        raise SystemExit(code or 2)
    pdf = out / (wrapper + ".pdf")
    doc = fitz.open(pdf)
    record.update(pdf_sha256=sha256(pdf), page_count=len(doc), toc=doc.get_toc())
    (out / "pages.json").write_text(json.dumps([
        {"pdf_page": i + 1, "printed_page": p.get_label(), "text": p.get_text()}
        for i, p in enumerate(doc)], ensure_ascii=False, indent=2) + "\n")
    frozen.mkdir(parents=True)
    for p in inputs + figures:
        dest = frozen / p.relative_to(release)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dest)
    for ext in ("pdf", "log", "aux", "toc", "fls", "synctex.gz"):
        p = out / f"{wrapper}.{ext}"
        if p.exists():
            shutil.copy2(p, frozen / p.name)
    shutil.copy2(out / "console.log", frozen / "console.log")
    (frozen / "manifest.json").write_text(json.dumps(record, indent=2) + "\n")
    (out / "build_record.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({k: v for k, v in record.items() if k not in ("source_hashes", "toc")}, indent=2))


if __name__ == "__main__":
    main()
