"""Verify a complete four-claim run offline. Passage matches do not score answers."""

import argparse
import json
from pathlib import Path
import re

from collect_tool_outputs import read_jsonl
from ra_read_options import coverage
from ra_source_use import ARMS, BANK, build_inputs, inspect
from ra_sources import SEARCH, normalize
from run_model import require_under_runs


def reference_details(answer, key):
    """Report literal 'page N' mentions and matched phrases, without inferring support."""
    refs = answer["evidence_refs"]
    pages = re.findall(r"\bpage\s+(\d+)\b", " ".join(refs), re.IGNORECASE)
    texts = [normalize(ref) for ref in refs]
    matches = sum(any(normalize(quote) in text for text in texts) for quote in key["key_quotes"])
    return pages, matches


def review(inputs, full):
    prompts = build_inputs(inputs, review=True)
    # Unlike the diagnostic verifier, never count a pilot or a partial run.
    info, _, rows = inspect(full, inputs, prompts, "full")
    calls = read_jsonl(inputs / "calls.jsonl")
    keys = read_jsonl(BANK / "answer_key.jsonl")
    print(f"Verified {len(rows)} answers and {len(prompts)} intact triples in full")
    print("First normalized reference matches in source passages only")
    for record, key in zip(calls, keys, strict=True):
        first = coverage(record["calls"], key)["first"]
        search = sum(tool == SEARCH for tool in first.values())
        # build_inputs has reopened every control quotation in its pinned PDF.
        print(f"{key['id']}: search {search}, chain {len(first)}, supplied {len(key['key_quotes'])}")
    by_id = {key["id"]: key for key in keys}
    print("Answer references only (literal page N and normalized key phrases)")
    for row in rows:
        answer = json.loads(row["answer"])
        pages, matches = reference_details(answer, by_id[row["id"]])
        print(f"{row['id']} {row['condition']}: {answer['decision']}, "
              f"pages {', '.join(pages) or '-'}, phrases {matches}")
    for arm in ARMS:
        group = [row for row in rows if row["condition"] == arm]
        prompt = sum(row["usage"]["prompt_tokens"] for row in group)
        completion = sum(row["usage"]["completion_tokens"] for row in group)
        seconds = sum(row["seconds"] for row in group)
        print(f"{arm}: {prompt} prompt tokens, {completion} completion tokens, {seconds:.1f} s")
    print(f"Answers SHA-256 {info['answers_sha256']}")
    print("This checks saved evidence and timing. Read the answers to judge support.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("full", type=Path)
    args = parser.parse_args()
    try:
        review(require_under_runs(args.inputs, "inputs"), require_under_runs(args.full, "full"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Cannot verify full source-use run. {error}\n")
