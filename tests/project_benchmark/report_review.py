"""Check ordered argument anchors in rendered scientific reports."""

import shutil
import subprocess

from collect_tool_outputs import HERE, ROOT, read_json
from ra_sources import check

SPEC = HERE / "banks/report_review_protocols_2026-12-17.json"


def normalize(text):
    return " ".join(text.split())


def ordered(text, anchors):
    cursor = 0
    for anchor in anchors:
        found = text.find(anchor, cursor)
        if found < 0:
            return False
        cursor = found + len(anchor)
    return True


def review(report):
    """Check all predeclared anchors in the actual rendered page text."""
    command = shutil.which("pdftotext")
    check(command is not None, "Poppler pdftotext is required for rendered report checks")
    pdf = ROOT / report["pdf"]
    check(pdf.is_file(), "Missing rendered report " + str(pdf))
    checks = []
    check(report["checks"], "Missing report checks")
    check(len({t["id"] for t in report["checks"]}) == len(report["checks"]), "Duplicate check ID")
    for test in report["checks"]:
        pages = test["pages"]
        check(pages and pages == sorted(set(pages)) and all(type(i) is int and i > 0 for i in pages),
              "Use unique positive PDF pages in reading order")
        page_texts = []
        for page in test["pages"]:
            result = subprocess.run([command, "-f", str(page), "-l", str(page), "-layout",
                                     str(pdf), "-"], check=True, text=True, capture_output=True)
            page_texts.append(normalize(result.stdout))
        text = " ".join(page_texts)
        anchors = [normalize(anchor) for anchor in test["ordered_anchors"]]
        label = report["id"] + "/" + test["id"]
        check(len(anchors) >= 2 and all(anchors) and len(set(anchors)) == len(anchors), label)
        check(ordered(text, anchors), "Missing or reordered text in " + label)
        for anchor in anchors:
            check(not ordered(text.replace(anchor, ""), anchors), "Missed deletion in " + label)
        inverted = " ".join(anchors[::-1])
        check(not ordered(inverted, anchors), "Missed inversion in " + label)
        checks.append(dict(id=test["id"], pages=pages, anchors=len(anchors),
                           rejected_deletions=len(anchors), rejected_inversion=True))
    return dict(id=report["id"], pdf=report["pdf"], checks=checks)


def run(path=SPEC):
    spec = read_json(path)
    check(spec["schema_version"] == "aipostdoc.report_review.v1", "Unsupported report test schema")
    rows = [review(report) for report in spec["reports"]]
    check(rows and len({r["id"] for r in rows}) == len(rows), "Repeated report test")
    return dict(spec=str(path), reports=len(rows), ordered_checks=sum(len(r["checks"]) for r in rows),
                anchors=sum(c["anchors"] for r in rows for c in r["checks"]), results=rows)
