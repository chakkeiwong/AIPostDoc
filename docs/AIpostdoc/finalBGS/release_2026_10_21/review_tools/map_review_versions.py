#!/usr/bin/env python3
"""Map PDF page content between two frozen builds; never issue a review verdict."""
import argparse
import difflib
import hashlib
import json
import re
from pathlib import Path

import fitz


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pages(path):
    result = []
    with fitz.open(path) as document:
        for page in document:
            blocks = []
            for block in page.get_text("blocks"):
                text = block[4]
                if block[3] < 60:  # running header, including printed folio
                    continue
                if block[1] > 730 and text.strip().isdigit():
                    continue  # chapter-opening folio
                blocks.append(text)
            result.append(re.sub(r"\s+", "", "".join(blocks)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("output")
    args = parser.parse_args()
    before, after = Path(args.before), Path(args.after)
    old, new = pages(before), pages(after)
    index = {}
    for i, content in enumerate(old, 1):
        index.setdefault(content, []).append(i)
    rows = []
    for j, content in enumerate(new, 1):
        matches = index.get(content, [])
        if matches:
            i = min(matches, key=lambda p: abs(p - j))
            rows.append({"new_page": j, "old_page": i,
                         "relation": "identical_body_text_ignoring_whitespace",
                         "body_sha256": hashlib.sha256(content.encode()).hexdigest()})
        else:
            candidates = range(max(1, j - 6), min(len(old), j + 6) + 1)
            scored = [(difflib.SequenceMatcher(None, old[i - 1], content).ratio(), i)
                      for i in candidates]
            score, i = max(scored)
            rows.append({"new_page": j, "old_page_hint": i,
                         "relation": "changed_or_reflowed_requires_inspection",
                         "similarity_navigation_only": score})
    record = {"before": str(before), "before_sha256": sha(before),
              "after": str(after), "after_sha256": sha(after),
              "method": "Remove running headers/folios and whitespace only. Exact body equality supports content carry; similarity is navigation only. Neither proves rendering or comprehension.",
              "pages": rows}
    Path(args.output).write_text(json.dumps(record, indent=2) + "\n")
    changed = [row["new_page"] for row in rows if "old_page_hint" in row]
    print(json.dumps({"identical_body_pages": len(rows) - len(changed),
                      "changed_or_reflowed_pages": changed}, indent=2))


if __name__ == "__main__":
    main()
