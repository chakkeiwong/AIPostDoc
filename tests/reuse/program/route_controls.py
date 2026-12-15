"""Compare equal-budget retrieval policies using the same recorded rankings."""
import argparse
import json
from pathlib import Path

from evaluation import route_selection
from master import ROOT


ROUTES = {"ra_then_guard": ("ra", "guard"), "guard_then_ra": ("guard", "ra")}


def controls(rows, key):
    output = {}
    records = {(row["arm"], row["route"], row["id"]): row for row in rows}
    arms = ("plain", "checklist")
    if len(records) != len(rows) or set(records) != {(a, r, c) for a in arms for r in ROUTES for c in key}:
        raise ValueError("Incomplete or duplicate routed comparison")
    for arm in arms:
        selections = {name: {} for name in (*ROUTES, "ra_twice", "guard_twice")}
        for case_id in key:
            r = {route: records[arm, route, case_id] for route in ROUTES}
            if r["ra_then_guard"]["queries"] != r["guard_then_ra"]["queries"]:
                raise ValueError(f"Query mismatch in {arm}/{case_id}")
            hits = {}
            for route, (first, second) in ROUTES.items():
                row = r[route]
                if (row["first_tool"], row["second_tool"]) != (first, second):
                    raise ValueError(f"Wrong retriever in {arm}/{route}/{case_id}")
                hits[0, first] = row["first_query_hits"]
                hits[1, second] = row["second_query_hits"]
                selected = route_selection(hits[0, first], hits[1, second])
                if selected != row["selected"]:
                    raise ValueError(f"Saved selection disagrees in {arm}/{route}/{case_id}")
                selections[route][case_id] = selected
            for tool in ("ra", "guard"):
                selections[f"{tool}_twice"][case_id] = route_selection(hits[0, tool], hits[1, tool])
        output[arm] = {}
        for policy, picks in selections.items():
            found = {c for c, ids in picks.items() if set(key[c]["evidence"]) <= set(ids)}
            pairs = sorted(c[:-2] for c in found if c.endswith("_a") and c[:-1] + "b" in found)
            output[arm][policy] = {"calls_per_case": 2, "selections": picks, "complete_cases": sorted(found),
                                   "complete_pairs": pairs, "cases": len(found), "pairs": len(pairs)}
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("route_log", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.route_log.read_text().splitlines()]
    key = json.loads((ROOT / "tests/reuse/key.json").read_text())
    with args.output.open("x") as stream:
        json.dump(controls(rows, key), stream, indent=2)
        stream.write("\n")
