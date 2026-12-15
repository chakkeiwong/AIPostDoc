"""Replay the integrated answer step with query-balanced two-slot routing."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import model
from evaluation import route_selection
sys.path.insert(0, str(ROOT / "tests/reuse"))
import compare

ANSWERABILITY = (
    " Set answerable=yes if the excerpts contain enough evidence to decide whether the question's claim is true or false. "
    "Use this field only to report evidence sufficiency. State the conclusion separately."
)


def load_queries(path, cases):
    all_rows = [json.loads(line) for line in path.read_text().splitlines()]
    rows = [row for row in all_rows if row.get("phase", row.get("task")) == "query"]
    expected = {(arm, family) for arm in ("plain", "checklist")
                for family in {case["id"][:-2] for case in cases}}
    keys = {(row.get("arm", row.get("mode")), row.get("label")) for row in rows}
    if len(rows) != len(expected) or len(keys) != len(expected) or keys != expected:
        raise ValueError("Need one saved generated query pair per arm and question family")
    queries = {}
    for row in rows:
        if row.get("finish") != "stop":
            raise ValueError(f"Incomplete generated query: {row.get('arm')}/{row.get('label')}")
        pair = json.loads(row["answer"])
        if set(pair) != {"first", "second"} or not all(isinstance(x, str) and x.strip() for x in pair.values()):
            raise ValueError(f"Invalid query pair: {row.get('arm')}/{row.get('label')}")
        queries[(row.get("arm", row.get("mode")), row["label"])] = [pair["first"], pair["second"]]
    return queries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("query_log", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--until", required=True)
    args = parser.parse_args()
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        parser.error("CPU-only run required")
    deadline = datetime.fromisoformat(args.until.replace("Z", "+00:00"))
    if deadline.tzinfo is None or not 0 < deadline.timestamp() - time.time() <= 22 * 3600:
        parser.error("Set a timezone-aware deadline no more than 22 hours away")
    model_path = args.work / "models/qwen.gguf"
    model.verify_model(model_path)
    cases = json.loads((ROOT / "tests/reuse/questions.json").read_text())
    compare.check_sources()
    sys.path.insert(0, str(compare.CACHE))
    from llama_cpp import Llama
    llm = Llama(model_path=str(model_path), chat_format="chatml", n_gpu_layers=0, n_ctx=2048,
                n_threads=6, n_threads_batch=6, seed=0, verbose=False)
    query_pairs = load_queries(args.query_log, cases)
    routes = {"ra_then_guard": ("ra", "guard"), "guard_then_ra": ("guard", "ra")}
    total = 0
    with args.dest.open("x") as output:
        for arm in ("plain", "checklist"):
            pairs = {case["id"][:-2]: query_pairs[(arm, case["id"][:-2])] for case in cases}
            by_query = []
            for index in range(2):
                query_cases = [{**case, "question": pairs[case["id"][:-2]][index]} for case in cases]
                selected, _ = compare.retrieve(query_cases, readers=("ra", "guard"))
                by_query.append(selected)
            for route, tools in routes.items():
                first_tool, second_tool = tools
                for case in cases:
                    case_id = case["id"]
                    first_hits = by_query[0][first_tool][case_id]
                    second_hits = by_query[1][second_tool][case_id]
                    passage_ids = route_selection(first_hits, second_hits)
                    excerpts = "\n".join(f"[{i}] {case['passages'][i-1]}" for i in passage_ids)
                    instruction = (
                        "Use only these excerpts. Can the evidence settle the question? State the conclusion, cite passage numbers, "
                        "explain briefly, propose the next check and name any missing fact." + ANSWERABILITY
                    )
                    if arm == "checklist":
                        instruction += " " + model.CHECKLIST
                    prompt = instruction + "\n" + case["question"] + "\n" + excerpts
                    props = {
                        "answerable": {"enum": ["yes", "no"]},
                        "citations": {"type": "array", "items": {"type": "integer"}, "uniqueItems": True},
                        "explanation": {"type": "string"},
                        "next_action": {"type": "string"},
                    }
                    schema = {"type": "json_object", "schema": {"type": "object", "properties": props,
                              "required": list(props), "additionalProperties": False}}
                    if time.time() >= deadline.timestamp():
                        raise TimeoutError("Campaign deadline")
                    llm.reset()
                    start = time.monotonic()
                    response = llm.create_chat_completion(messages=[{"role": "user", "content": prompt}],
                                                          response_format=schema, temperature=0,
                                                          max_tokens=320, seed=0)
                    choice = response["choices"][0]
                    row = {
                        "phase": "route_answer", "arm": arm, "route": route, "id": case_id,
                        "queries": pairs[case_id[:-2]], "first_tool": first_tool,
                        "first_query_hits": first_hits, "second_tool": second_tool,
                        "second_query_hits": second_hits, "selected": passage_ids,
                        "prompt": prompt, "answer": choice["message"]["content"],
                        "finish": choice["finish_reason"], "limit": 320,
                        "usage": response["usage"], "seconds": round(time.monotonic() - start, 3),
                    }
                    output.write(json.dumps(row, ensure_ascii=False) + "\n")
                    output.flush()
                    total += 1
                    print(total, arm, route, case_id, choice["finish_reason"], flush=True)
    if total != 56:
        raise ValueError(f"Expected 56 route-balanced answers, got {total}")


if __name__ == "__main__":
    main()
