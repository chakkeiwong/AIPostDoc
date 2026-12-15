"""Check two comparisons on supplied operands, without a model or text parser."""
import json
from pathlib import Path
import sys

import pandas as pd
from packaging.specifiers import SpecifierSet

from model import load_inputs


def checks(work):
    inputs = load_inputs(work)
    answers = {}
    for row in inputs["sufficient"]:
        if row["id"].startswith("trends_"):
            # This bank has a literal closed interval and one fixed rule.
            rule, observation = row["passages"]["2"], row["passages"]["3"]
            if "if the pre-treatment trend interval excludes zero" not in rule:
                raise ValueError("Unexpected decision rule")
            numbers = observation.partition("[")[2].partition("]")[0]
            lo, hi = map(int, numbers.split(","))
            interval = pd.Interval(lo, hi, closed="both")
            answers[row["id"]] = {"bounds": [lo, hi], "pause": 0 not in interval}
    if {k: v["pause"] for k, v in answers.items()} != {"trends_a": True, "trends_b": False}:
        raise ValueError("Check interval operands and rule")
    for row in inputs["transfer"]:
        metadata, active = row["passages"]["1"], row["passages"]["2"]
        spec = SpecifierSet(metadata.split("requires Python ")[1].removesuffix("."))
        value = None
        if active.startswith("The active interpreter is Python "):
            value = active.split()[-1].removesuffix(".")
        answers[row["id"]] = {"requirement": str(spec), "version": value,
                              "meets_range": None if value is None else spec.contains(value)}
    expected = {"inside": True, "outside": False, "unknown": None}
    if any(answers[k]["meets_range"] is not v for k, v in expected.items()):
        raise ValueError("Check version range and active interpreter")
    return answers


if __name__ == "__main__":
    output = checks(Path(sys.argv[1]))
    with Path(sys.argv[2]).open("x") as stream:
        json.dump(output, stream, indent=2)
        stream.write("\n")
