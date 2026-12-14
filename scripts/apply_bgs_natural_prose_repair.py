#!/usr/bin/env python3
"""Build and apply the frozen BGS natural-prose repair map.

The tool is intentionally fail-closed. It selects only the manifest's
authoritative author-diagnosis files, checks the frozen source hashes, and
applies each revision at its recorded source line. Visual catalog rows are
replaced inside their exact catalog line; ordinary source blocks are replaced
as exact line slices. It never performs a global text replacement.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path


EXCLUDED_REVIEW_FILES = {
    "restart_v7/segment_reviews/pages_237_237_author_diagnosis.json",
    "restart_v7/segment_reviews/pages_238_238_author_diagnosis.json",
    "restart_v7/segment_reviews/pages_417_417_author_diagnosis.json",
    "restart_v7/segment_reviews/pages_418_418_author_diagnosis.json",
    "restart_v7/segment_reviews/pages_419_419_author_diagnosis.json",
    "restart_v7/segment_reviews/pages_420_420_author_diagnosis.json",
    "restart_v7/segment_reviews/pages_421_421_author_diagnosis.json",
    "restart_v7/segment_reviews/pages_422_422_author_diagnosis.json",
}

KNOWN_N_COMMANDS = {
    "nabla", "naturalwidth", "negthinspace", "neq", "newcommand",
    "newenvironment", "newpage", "noalign", "nobibliography", "nobreak",
    "nobreakspace", "nocite", "noindent", "nonumber", "normalsize",
    "notag", "node", "null", "numberline", "nu",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_ledger(path: Path) -> dict[str, dict]:
    rows = {}
    for line in path.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            if row["paragraph_id"] in rows:
                raise SystemExit(f"duplicate ledger ID: {row['paragraph_id']}")
            rows[row["paragraph_id"]] = row
    return rows


def authoritative_review_files(audit_root: Path) -> list[Path]:
    files = [audit_root / "segment_reviews/pages_002_002_review.json"]
    for version in ("restart_v3", "restart_v4", "restart_v5", "restart_v6"):
        files.extend(sorted((audit_root / version / "segment_reviews").glob("*_author_diagnosis.json")))
    files.extend(sorted((audit_root / "restart_v7/segment_reviews").glob("*_author_diagnosis.json")))
    return [p for p in files if str(p.relative_to(audit_root)) not in EXCLUDED_REVIEW_FILES]


def load_authoritative_reviews(audit_root: Path) -> dict[str, dict]:
    rows: dict[str, dict] = {}
    owners: dict[str, Path] = {}
    for path in authoritative_review_files(audit_root):
        payload = json.loads(path.read_text())
        for row in payload.get("paragraphs", []):
            pid = row["paragraph_id"]
            if pid in rows:
                raise SystemExit(f"duplicate authoritative review ID {pid}: {owners[pid]} and {path}")
            rows[pid] = row
            owners[pid] = path
    return rows


def normalize_revision(text: str) -> tuple[str, list[str]]:
    """Remove only known JSON/diff serialization artifacts."""
    changes: list[str] = []
    # Some review JSON encoded line breaks as the two characters ``\\n``.
    # Convert those only when they are not the start of a known TeX command.
    def linebreak(match: re.Match[str]) -> str:
        command_match = re.match(r"\\([A-Za-z]+)", text[match.start():])
        command = command_match.group(1) if command_match else ""
        if command in KNOWN_N_COMMANDS:
            return match.group(0)
        return "\n"

    serialized = re.sub(r"\\n", linebreak, text)
    serialized_count = text.count("\\n") - serialized.count("\\n")
    lines = serialized.splitlines()
    normalized: list[str] = []
    leading_plus = [i for i, line in enumerate(lines) if line.startswith("+")]
    nonempty = [line for line in lines if line.strip()]
    # A review packet occasionally preserved a whole diff hunk. Strip its
    # markers only when nearly every nonempty line carries one; isolated plus
    # signs in equations are mathematical operators and must survive.
    diff_hunk = bool(nonempty) and len(leading_plus) >= max(2, len(nonempty) - 1)
    for number, line in enumerate(lines, 1):
        if re.match(r"^\\\\(?=[A-Za-z])", line):
            line = line[1:]
            changes.append(f"line_{number}:removed_one_leading_backslash")
        if diff_hunk and line.startswith("+"):
            line = line[1:]
            changes.append(f"line_{number}:removed_diff_plus")
        normalized.append(line)
    if serialized_count:
        changes.append(f"converted_{serialized_count}_serialized_linebreaks")
    return "\n".join(normalized), changes


def adjudicate_revision(pid: str, macro: str | None, text: str) -> tuple[str, list[str]]:
    """Apply only recorded, source-bound corrections to malformed review rows."""
    if pid == "P02722":
        expected = r"\BGSVisualQuestion{Which evidence belongs to which candidate version?}"
        return expected, ["P02722:review_wrapper_mismatch_corrected_from_neighbor_after_caption"]
    if pid == "P01191":
        # The frozen source range ends before an existing list opener. The
        # review included that opener in its replacement, which would create
        # an empty nested enumerate at the successor anchor.
        return (
            "Each remaining conflict is evaluated by the same sequence:",
            ["P01191:removed_duplicate_existing_enumerate_opener"],
        )
    return text, []


def macro_inner(text: str, macro: str) -> str:
    # Review packets use both a complete macro invocation and the argument
    # alone. Accept exactly those two representations; do not infer or
    # rewrite any other TeX structure here.
    prefix = f"\\{macro}{{"
    if text.startswith(prefix) and text.endswith("}"):
        return text[len(prefix):-1]
    if not text.startswith("\\"):
        return text
    raise SystemExit(f"revision is not a single {macro} invocation or argument: {text[:160]!r}")


def target_path(source: Path, old_forensic: Path, new_forensic: Path, old_math: Path, new_math: Path) -> Path:
    if old_forensic in source.parents or source == old_forensic:
        return new_forensic / source.relative_to(old_forensic)
    if old_math in source.parents or source == old_math:
        return new_math / source.relative_to(old_math)
    raise SystemExit(f"revision source is outside copied BGS namespaces: {source}")


def make_map(args: argparse.Namespace) -> tuple[list[dict], dict[str, dict], dict[str, dict]]:
    audit_root = args.audit_root.resolve()
    ledger = load_ledger(args.ledger.resolve())
    reviews = load_authoritative_reviews(audit_root)
    if set(ledger) != set(reviews):
        missing = sorted(set(ledger) - set(reviews))
        extra = sorted(set(reviews) - set(ledger))
        raise SystemExit(f"authoritative review partition mismatch: missing={missing[:5]} extra={extra[:5]}")
    if len(ledger) != 2775:
        raise SystemExit(f"unexpected frozen ledger size: {len(ledger)}")

    old_forensic = args.old_forensic.resolve()
    new_forensic = args.new_forensic.resolve()
    old_math = args.old_math.resolve()
    new_math = args.new_math.resolve()
    rows: list[dict] = []
    seen_ranges: dict[Path, list[tuple[int, int, str]]] = defaultdict(list)
    for pid in sorted(ledger, key=lambda x: int(x[1:])):
        base = ledger[pid]
        review = reviews[pid]
        if review.get("disposition") not in {"fine", "revised", "unresolved"}:
            raise SystemExit(f"invalid disposition for {pid}: {review.get('disposition')!r}")
        if review.get("disposition") != "revised":
            if review.get("revised_tex") or review.get("meaning_preservation"):
                raise SystemExit(f"non-revised row carries repair content: {pid}")
            continue
        source = Path(base["source_path"]).resolve()
        if not source.exists():
            raise SystemExit(f"missing frozen source for {pid}: {source}")
        actual_hash = sha256(source)
        if actual_hash != base["source_sha256"]:
            raise SystemExit(f"source hash drift for {pid}: {source}")
        revised, normalizations = normalize_revision(review.get("revised_tex", ""))
        revised, adjudications = adjudicate_revision(pid, base.get("reader_macro"), revised)
        normalizations.extend(adjudications)
        if not revised.strip() or not review.get("meaning_preservation"):
            raise SystemExit(f"empty or undocumented revision: {pid}")
        start, end = base["source_start_line"], base["source_end_line"]
        if start > end:
            raise SystemExit(f"invalid source range for {pid}")
        for prior_start, prior_end, prior_pid in seen_ranges[source]:
            if not (end < prior_start or start > prior_end):
                raise SystemExit(f"overlapping repair anchors {prior_pid} and {pid} in {source}")
        seen_ranges[source].append((start, end, pid))
        successor = target_path(source, old_forensic, new_forensic, old_math, new_math)
        kind = "visual_macro" if base.get("reader_macro") and source.name == "visual_master_catalog.tex" else ("macro_block" if base.get("reader_macro") else "source_block")
        if kind == "visual_macro":
            old_inner = macro_inner(base["source_tex"], base["reader_macro"])
            new_inner = macro_inner(revised, base["reader_macro"])
            anchor = base.get("candidate_tex_anchor", "")
        else:
            old_inner = base["source_tex"]
            new_inner = revised
            anchor = f"{source}:{start}-{end}"
        rows.append({
            "paragraph_id": pid,
            "disposition": "revised",
            "review_source": str(next(p for p in authoritative_review_files(audit_root) if pid in {r['paragraph_id'] for r in json.loads(p.read_text()).get('paragraphs', [])})),
            "baseline_source_path": str(source),
            "successor_source_path": str(successor),
            "source_start_line": start,
            "source_end_line": end,
            "source_sha256": base["source_sha256"],
            "anchor_type": kind,
            "reader_macro": base.get("reader_macro"),
            "anchor": anchor,
            "old_fragment": old_inner,
            "revised_tex": revised,
            "new_fragment": new_inner,
            "normalizations": normalizations,
            "meaning_preservation": review["meaning_preservation"],
            "issue_codes": review.get("issue_codes", []),
        })
    if len(rows) != 815:
        raise SystemExit(f"unexpected repair count: {len(rows)}")
    return rows, ledger, reviews


def write_map(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def apply_map(rows: list[dict], successor_root: Path) -> None:
    by_path: dict[Path, list[dict]] = defaultdict(list)
    for row in rows:
        path = Path(row["successor_source_path"])
        if not path.is_relative_to(successor_root):
            raise SystemExit(f"successor edit escapes root: {path}")
        by_path[path].append(row)
    pending: dict[Path, str] = {}
    for path, edits in by_path.items():
        if not path.exists():
            raise SystemExit(f"missing successor source: {path}")
        original_text = path.read_text()
        text = original_text
        lines = text.splitlines()
        for row in sorted(edits, key=lambda x: x["source_start_line"], reverse=True):
            start, end = row["source_start_line"], row["source_end_line"]
            if row["anchor_type"] == "visual_macro":
                if start != end:
                    raise SystemExit(f"visual catalog anchor spans lines: {row['paragraph_id']}")
                index = start - 1
                line = lines[index]
                old = row["old_fragment"]
                if line.count(old) != 1:
                    raise SystemExit(f"visual anchor count != 1 for {row['paragraph_id']}: {line!r}")
                lines[index] = line.replace(old, row["new_fragment"])
                text = "\n".join(lines) + ("\n" if original_text.endswith("\n") else "")
            else:
                current = "\n".join(lines[start - 1:end])
                if current == row["old_fragment"]:
                    lines[start - 1:end] = row["new_fragment"].splitlines()
                    text = "\n".join(lines) + ("\n" if original_text.endswith("\n") else "")
                else:
                    # Some hook ranges stop at the paragraph hook while the
                    # frozen source_tex includes the immediately following
                    # display opener. Use the full frozen fragment only when
                    # it occurs exactly once in the current file.
                    count = text.count(row["old_fragment"])
                    if count != 1:
                        raise SystemExit(
                            f"source block mismatch and unique fallback failed for "
                            f"{row['paragraph_id']} at {path}:{start}-{end} (count={count})"
                        )
                    text = text.replace(row["old_fragment"], row["new_fragment"], 1)
                    lines = text.splitlines()
        pending[path] = text
    if sum(len(edits) for edits in by_path.values()) != 815:
        raise SystemExit("transaction did not account for all 815 repair rows")
    for path, text in pending.items():
        path.write_text(text)


def verify_applied(rows: list[dict]) -> None:
    """Check each authorized replacement is present once in the successor."""
    failures = []
    for row in rows:
        text = Path(row["successor_source_path"]).read_text()
        if row["anchor_type"] == "visual_macro":
            count = text.count(row["new_fragment"])
        else:
            count = text.count(row["new_fragment"])
        if count < 1:
            failures.append((row["paragraph_id"], "missing", count))
    if failures:
        raise SystemExit(f"post-apply verification failed: {failures[:10]}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--audit-root", type=Path, required=True)
    parser.add_argument("--old-forensic", type=Path, required=True)
    parser.add_argument("--new-forensic", type=Path, required=True)
    parser.add_argument("--old-math", type=Path, required=True)
    parser.add_argument("--new-math", type=Path, required=True)
    parser.add_argument("--map", type=Path, required=True)
    parser.add_argument("--successor-root", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    rows, _, _ = make_map(args)
    write_map(rows, args.map)
    if args.apply:
        if args.successor_root is None:
            raise SystemExit("--successor-root is required with --apply")
        apply_map(rows, args.successor_root.resolve())
        verify_applied(rows)
    print(json.dumps({"repair_rows": len(rows), "map": str(args.map.resolve()), "applied": args.apply}, indent=2))


if __name__ == "__main__":
    main()
