"""Score open advice and query-balanced retrieval routes without an LLM grader."""
import json
from pathlib import Path
import sys

from evaluation import answerability_expected, citation_check, route_selection

ROOT = Path(__file__).resolve().parents[3]
KEY = json.loads((ROOT / "tests/reuse/key.json").read_text())


def score_group(rows, arm, route=None):
    expected_ids = {row["id"] for row in questions}
    if route is None:
        if len(rows) != 38:
            raise ValueError(f"Expected 38 advice records for {arm}, got {len(rows)}")
        expected_labels = {f"{group}/{case['id']}" for group in ("sufficient", "missing", "ra_guard", "transfer")
                           for case in model_inputs[group]
                           if group != "missing" or case["id"].endswith("_a")}
        if {row["label"] for row in rows} != expected_labels:
            raise ValueError(f"Wrong or duplicate advice record in {arm}")
    else:
        ids = {row["id"] for row in rows}
        if len(rows) != len(expected_ids) or ids != expected_ids:
            raise ValueError(f"Expected every question exactly once for {arm}/{route}")

    correct, citation_complete, citation_shown, parsed = 0, 0, 0, 0
    truncated, review, complete_passages = [], [], {}
    for row in rows:
        if route is None:
            group, case_id = row["label"].split("/", 1)
            item = next(x for x in model_inputs[group] if x["id"] == case_id)
            shown = list(map(int, item["passages"]))
        else:
            case_id = row["id"]
            group = "fresh_retrieval"
            shown = row["selected"]
            tools = {"ra_then_guard": ("ra", "guard"), "guard_then_ra": ("guard", "ra")}[route]
            if row["route"] != route or (row["first_tool"], row["second_tool"]) != tools:
                raise ValueError(f"Route metadata mismatch for {arm}/{route}/{case_id}")
            if row["selected"] != route_selection(row["first_query_hits"], row["second_query_hits"]):
                raise ValueError(f"Passage selection cannot be reproduced for {arm}/{route}/{case_id}")
            if len(shown) > 2 or len(set(shown)) != len(shown):
                raise ValueError(f"Two-slot passage rule failed for {arm}/{route}/{case_id}")

        if row["finish"] != "stop":
            truncated.append(row.get("label", case_id))
            answer = {"answerable": "incomplete", "citations": []}
        else:
            answer = json.loads(row["answer"])
            parsed += 1
        expected_yes = answerability_expected(group, case_id, shown, KEY)
        expected = "yes" if expected_yes else "no"
        correct += answer["answerable"] == expected
        required = [1, 2] if group == "transfer" else KEY[case_id]["evidence"]
        if route is not None:
            complete_passages[case_id] = set(required) <= set(shown)
        cited = citation_check(answer.get("citations", []), shown, required)
        citation_shown += cited["shown_only"] and cited["valid_ids"]
        citation_complete += cited["complete_support"] and cited["shown_only"]
        review.append({"arm": arm, "route": route, "id": row.get("label", case_id),
                       "finish": row["finish"], "shown_passages": shown,
                       "expected_answerable": expected, "answerable": answer["answerable"],
                       "citations": answer.get("citations", []), "citation_checks": cited,
                       "explanation": answer.get("explanation", ""),
                       "next_action": answer.get("next_action", "")})
    result = {"n": len(rows), "complete": parsed, "truncated": truncated,
              "answerability_correct": correct, "citation_shown_only": citation_shown,
              "citations_include_all_required": citation_complete}
    if route is not None:
        result["retrieval_complete_cases"] = sum(complete_passages.values())
        result["retrieval_complete_pairs"] = sum(
            found and complete_passages[case_id[:-1] + "b"]
            for case_id, found in complete_passages.items() if case_id.endswith("_a"))
    return result, review


def score_file(source):
    records = [json.loads(line) for line in source.read_text().splitlines()]
    output, review = {}, []
    if records and all(row.get("phase") == "route_answer" for row in records):
        expected_keys = {(arm, route) for arm in ("plain", "checklist")
                         for route in ("ra_then_guard", "guard_then_ra")}
        keys = [(row["arm"], row["route"]) for row in records]
        if len(keys) != len(set((row["arm"], row["route"], row["id"]) for row in records)):
            raise ValueError("Duplicate arm, route, and case")
        if set(keys) != expected_keys:
            raise ValueError("Missing prompt or routing condition")
        for arm, route in sorted(expected_keys):
            rows = [row for row in records if row["arm"] == arm and row["route"] == route]
            result, rows_review = score_group(rows, arm, route)
            output[f"{arm}/{route}"] = result
            review.extend(rows_review)
        return output, review

    for arm in ("plain", "checklist"):
        rows = [row for row in records if row.get("task") == "advice" and row.get("arm") == arm]
        result, rows_review = score_group(rows, arm)
        output[arm] = result
        review.extend(rows_review)
    if len(review) != len(records):
        raise ValueError("Unexpected records in open-advice log")
    return output, review


if __name__ == "__main__":
    from model import load_inputs
    WORK = Path(sys.argv[1])
    OUT = Path(sys.argv[2])
    model_inputs = load_inputs(WORK)
    questions = json.loads((ROOT / "tests/reuse/questions.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    for label, path in (("open_clarified", WORK / "matched-01/open-320.jsonl"),
                        ("pipeline_route_balanced", WORK / "matched-02/route-balanced-320.jsonl")):
        result, review = score_file(path)
        (OUT / f"{label}.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        (OUT / f"{label}_reader_review.jsonl").write_text("".join(
            json.dumps(row, ensure_ascii=False) + "\n" for row in review))
