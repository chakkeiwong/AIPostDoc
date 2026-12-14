#!/usr/bin/env python3
"""Extract and rebuild a manuscript bundle; check dependency and PDF equivalence."""
import argparse
import hashlib
import json
import platform
import re
import shutil
import subprocess
import tarfile
import time
from pathlib import Path

import fitz


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def navigation(document):
    def canonical(value):
        if isinstance(value, fitz.Point):
            return [value.x, value.y]
        if isinstance(value, fitz.Rect):
            return list(value)
        if isinstance(value, dict):
            return {key: canonical(item) for key, item in value.items()
                    if key not in {"xref", "id"}}
        if isinstance(value, (list, tuple)):
            return [canonical(item) for item in value]
        return value
    return {"bookmarks": canonical(document.get_toc(simple=False)),
            "labels": [page.get_label() for page in document],
            "links": [canonical(page.get_links()) for page in document]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--extract-to", type=Path, required=True)
    parser.add_argument("--attempt", default="1")
    args = parser.parse_args()
    release = Path(__file__).resolve().parents[1]
    frozen = release / "build_evidence" / args.tag
    if not args.attempt.isdigit():
        parser.error("attempt must be numeric")
    evidence = release / "build_evidence" / (args.tag + "_package_verification" +
        ("" if args.attempt == "1" else "_attempt" + args.attempt))
    if args.extract_to.exists() or evidence.exists():
        parser.error("verification and extraction directories must be new")
    evidence.mkdir()
    args.extract_to.mkdir(parents=True)
    with tarfile.open(args.archive) as archive:
        archive.extractall(args.extract_to, filter="data")
    bundle = (args.extract_to / "bgs_release_source").resolve()
    if (bundle / "build").exists():
        raise RuntimeError("package contains a nonempty build baseline")
    inputs = json.loads((bundle / "dependency_manifest.json").read_text())
    manifest = json.loads((frozen / "manifest.json").read_text())
    if inputs["frozen_pdf_sha256"] != manifest["pdf_sha256"]:
        raise RuntimeError("package does not identify the requested frozen PDF")
    for row in inputs["files"]:
        if sha(bundle / row["path"]) != row["sha256"]:
            raise RuntimeError("packaged input hash mismatch: " + row["path"])
    command = ["sh", "build.sh"]
    start = time.monotonic()
    with (evidence / "console.log").open("w") as log:
        code = subprocess.run(command, cwd=bundle, stdout=log,
                              stderr=subprocess.STDOUT).returncode
    record = {"command": command, "cwd": str(bundle), "exit_code": code,
              "wall_seconds": time.monotonic() - start,
              "archive": str(args.archive), "archive_sha256": sha(args.archive),
              "frozen_tag": args.tag, "frozen_pdf_sha256": manifest["pdf_sha256"],
              "platform": platform.platform(), "python": platform.python_version(),
              "pymupdf": fitz.VersionBind, "render_dpi": 72,
              "environment": "Local CPU manuscript build; no simulation or GPU library",
              "git_commit": subprocess.check_output(
                  ["git", "rev-parse", "HEAD"], cwd=release, text=True).strip(),
              "plan": "docs/plans/bgs_document_release_master_program_2026_10_21.md",
              "random_seeds": "N/A: deterministic document build",
              "data_version": "Frozen manuscript and historical figure input hashes",
              "external_inputs": [], "project_inputs": []}
    wrapper = "bgs_release_candidate_2026_10_21"
    if code:
        (evidence / "verification.json").write_text(json.dumps(record, indent=2) + "\n")
        raise SystemExit(code)
    build = bundle / "build"
    workdir = bundle / "docs/AIpostdoc/finalBGS"
    allowed_system = [Path("/usr/share/texlive"), Path("/usr/local/texlive"),
                      Path("/usr/share/texmf"), Path("/var/lib/texmf"),
                      Path("/usr/share/fonts"), Path("/etc/texmf")]
    tex_root = Path(subprocess.check_output(
        ["kpsewhich", "--var-value=TEXMFROOT"], text=True).strip()).resolve()
    if not tex_root.is_dir() or tex_root == Path("/") or tex_root.is_relative_to(bundle):
        raise RuntimeError("invalid installed TeX root: " + str(tex_root))
    allowed_system.append(tex_root)
    record["installed_tex_root"] = str(tex_root)
    seen = set()
    for line in (build / (wrapper + ".fls")).read_text().splitlines():
        if not line.startswith("INPUT "):
            continue
        path = Path(line[6:])
        path = (path if path.is_absolute() else workdir / path).resolve()
        if path in seen or not path.is_file():
            continue
        seen.add(path)
        if path.is_relative_to(bundle):
            if not path.is_relative_to(build):
                record["project_inputs"].append({"path": str(path.relative_to(bundle)),
                                                 "sha256": sha(path)})
        elif any(path.is_relative_to(root) for root in allowed_system):
            record["external_inputs"].append(str(path))
        else:
            raise RuntimeError("undeclared input outside bundle/system TeX: " + str(path))
    expected = {row["path"]: row["sha256"] for row in inputs["files"]
                if row["compiled_input"]}
    actual = {row["path"]: row["sha256"] for row in record["project_inputs"]}
    record["compiled_inputs_exactly_match"] = actual == expected
    original = frozen / (wrapper + ".pdf")
    rebuilt = build / (wrapper + ".pdf")
    record["rebuilt_pdf_sha256"] = sha(rebuilt)
    a, b = fitz.open(original), fitz.open(rebuilt)
    record["page_counts"] = [len(a), len(b)]
    record["navigation_equal"] = navigation(a) == navigation(b)
    record["pages"] = []
    if len(a) == len(b):
        for number, (old, new) in enumerate(zip(a, b), 1):
            old_raster, new_raster = old.get_pixmap(dpi=72), new.get_pixmap(dpi=72)
            old_hash = hashlib.sha256(old_raster.samples).hexdigest()
            new_hash = hashlib.sha256(new_raster.samples).hexdigest()
            record["pages"].append({"pdf_page": number,
                "text_equal": old.get_text() == new.get_text(),
                "frozen_raster_sha256": old_hash, "rebuilt_raster_sha256": new_hash,
                "raster_equal": old_hash == new_hash and
                    (old_raster.width, old_raster.height) ==
                    (new_raster.width, new_raster.height)})
    log = (build / (wrapper + ".log")).read_text()
    record["build_diagnostics"] = {
        "overfull_boxes": len(re.findall(r"Overfull \\[hv]box", log)),
        "underfull_boxes": len(re.findall(r"Underfull \\[hv]box", log)),
        "warnings": [line for line in log.splitlines() if "Warning" in line],
        "tex_version": log.splitlines()[0]}
    record["passed"] = (record["compiled_inputs_exactly_match"] and len(a) == len(b)
        and record["navigation_equal"] and
        all(row["text_equal"] and row["raster_equal"] for row in record["pages"])
        and not record["build_diagnostics"]["overfull_boxes"]
        and not record["build_diagnostics"]["warnings"])
    record["claim"] = "Manuscript build reproducibility at recorded environment and raster resolution; no scientific-model or human-readability certification."
    for extension in ("pdf", "log", "fls", "aux", "toc"):
        shutil.copy2(build / (wrapper + "." + extension), evidence)
    for name in ("dependency_manifest.json", "SHA256SUMS", "build.sh"):
        shutil.copy2(bundle / name, evidence)
    (evidence / "verification.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({key: value for key, value in record.items()
                     if key not in {"pages", "external_inputs", "project_inputs"}}, indent=2))
    raise SystemExit(0 if record["passed"] else 2)


if __name__ == "__main__":
    main()
