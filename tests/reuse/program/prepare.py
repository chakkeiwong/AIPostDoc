"""Rebuild the public development inputs from the frozen test bank."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import compare


def prepare(work):
    cases = json.loads((compare.HERE / "questions.json").read_text())
    baseline = json.loads((compare.HERE / "baseline.json").read_text())
    selected = baseline["retrieved"]["ra_guard"]
    key = json.loads((compare.HERE / "key.json").read_text())
    if set(selected) != set(key) or set(selected) != {c["id"] for c in cases}:
        raise ValueError("Frozen baseline differs from current fixture IDs")
    for picks in selected.values():
        compare.check_picks(picks)
    inputs = {
        "questions": {c["id"][:-2]: c["question"] for c in cases},
        "choice": list(compare.orders(cases)),
        "records": [{field: c[field] for field in ("id", "question", "passages")} for c in cases],
        "sufficient": compare.advice(cases, "sufficient", None, None),
        "missing": compare.advice(cases, "missing", None, None),
        "ra_guard": [
            {"id": c["id"], "question": c["question"],
             "passages": {i: c["passages"][i - 1] for i in selected[c["id"]]},
             "task": "Use only the excerpts shown. Cite their numbers. If evidence is missing, "
                     "say what you need. Explain what the PI can conclude and suggest a next check."}
            for c in cases
        ],
    }
    out = work / "inputs"
    out.mkdir(parents=True, exist_ok=False)
    for name, rows in inputs.items():
        (out / (name + ".json")).write_text(json.dumps(rows, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    prepare(parser.parse_args().work)
