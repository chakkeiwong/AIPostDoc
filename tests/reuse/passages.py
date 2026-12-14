"""Call ResearchAssistant's public read_passages on a fresh extracted-text library."""

import json
from pathlib import Path
import sys
import tempfile


def rank(cases, source):
    sys.path.insert(0, source)
    from research_assistant.config import get_paths
    from research_assistant.query.research_tasks import read_passages

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        library = get_paths(root).papers_extracted
        library.mkdir(parents=True)
        for case in cases:
            (library / (case["id"] + ".txt")).write_text("\n\n".join(case["passages"]))
        results = {}
        for case in cases:
            result = read_passages(case["id"], case["question"], limit=2, root=root)
            if result["status"] not in ("passages", "partial_match", "no_passage"):
                raise ValueError(result["status"])
            results[case["id"]] = {
                "status": result["status"],
                "selected": [case["passages"].index(p["text"]) + 1 for p in result["passages"]],
            }
        return results


if __name__ == "__main__":
    print(json.dumps(rank(json.load(sys.stdin), sys.argv[1])))
