"""Score matched local answers and rankers without an LLM grader."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
WORK = Path(sys.argv[1])
OUT = Path(sys.argv[2])
sys.path.insert(0, str(HERE))
import model
from evaluation import answerability_expected, merge_query_rankings, query_distinctness
sys.path.insert(0, str(ROOT / "tests/reuse"))
import compare
compare.check_sources()
sys.path.insert(0, str(compare.CACHE))


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def run(limit):
    logs = read_jsonl(WORK / f"matched-01/{limit}.jsonl")
    inputs = model.load_inputs(WORK)
    tasks = list(model.tasks(inputs))
    keys = [(row["task"], row["mode"], row["label"]) for row in logs]
    if len(keys) != 146 or len(keys) != len(set(keys)) or set(keys) != {row[:3] for row in tasks}:
        raise ValueError("Expected the frozen 146-call surface exactly once")
    prompts = {(task, arm, label): model.make_prompt(arm, content, instruction)
               for task, arm, label, content, instruction, props in tasks}
    for entry, identity in zip(logs, keys, strict=True):
        if entry["limit"] != limit or entry["prompt"] != prompts[identity]:
            raise ValueError(f"Changed prompt or budget for {identity}")
    key = json.loads((ROOT / "tests/reuse/key.json").read_text())
    cases = json.loads((ROOT / "tests/reuse/questions.json").read_text())
    by_arm = {}
    worksheet = []
    for arm in ("plain", "checklist"):
        arm_logs = [row for row in logs if row["mode"] == arm]
        status = {task: [row for row in arm_logs if row["task"] == task]
                  for task in ("query", "choice", "advice")}
        result = {"calls": len(arm_logs), "finish_counts": {}, "truncated": {},
                  "choice": {}, "queries": {}, "search_results": {}, "answerability": {},
                  "raw_advice_review": []}
        for task_name, records in status.items():
            result["finish_counts"][task_name] = sum(row["finish"] == "stop" for row in records)
            result["truncated"][task_name] = [row["label"] for row in records if row["finish"] != "stop"]

        predictions = []
        for row in status["choice"]:
            answer = json.loads(row["answer"]) if row["finish"] == "stop" else {
                "response": None, "evidence": []}
            case_id, order = row["label"].split("/")
            predictions.append({"id": case_id, "order": order, **answer})
        result["choice"] = compare.score(predictions, key)

        queries = {}
        for row in status["query"]:
            if row["finish"] != "stop":
                raise ValueError(f"Query completion truncated: {arm}/{row['label']}")
            answer = json.loads(row["answer"])
            result["queries"][row["label"]] = answer
            queries[row["label"]] = [answer["first"], answer["second"]]
        proposed = compare.two_searches(cases, queries)
        result["query_distinctness"] = {
            family: query_distinctness(pair) for family, pair in queries.items()}
        result["search_results"] = proposed

        for row in status["advice"]:
            group, case_id = row["label"].split("/", 1)
            answer = json.loads(row["answer"]) if row["finish"] == "stop" else {
                "answerable": "incomplete", "explanation": "", "next_action": ""}
            item = next(candidate for candidate in inputs[group] if candidate["id"] == case_id)
            shown = sorted(map(int, item["passages"]))
            enough = answerability_expected(group, case_id, shown, key)
            expected = "yes" if enough else "no"
            result["answerability"][row["label"]] = {
                "answer": answer["answerable"], "expected": expected,
                "match": answer["answerable"] == expected}
            result["raw_advice_review"].append({
                "limit": limit, "arm": arm, "id": row["label"], "finish": row["finish"],
                "shown_passages": shown, "expected_answerable": expected,
                "answerable": answer["answerable"], "explanation": answer["explanation"],
                "next_action": answer["next_action"], "measurement": "superseded_ambiguous_prompt"})
            worksheet.append(result["raw_advice_review"][-1])
        by_arm[arm] = result

    baseline = json.loads((WORK / "replay.json").read_text())
    if baseline != json.loads((ROOT / "tests/reuse/baseline.json").read_text()):
        raise ValueError("Frozen retrieval baseline changed")
    all_runs = dict(baseline["retrieved"])
    for name in ("bank", "dense", "search", "qa"):
        path = WORK / f"matched-01/{name}.json"
        all_runs.update(json.loads(path.read_text()))
    all_runs.update(merge_query_rankings({
        arm: result["search_results"] for arm, result in by_arm.items()}))
    for left, right in (("ra", "minilm"), ("ra", "terrier"), ("guard", "minilm"), ("paperqa", "minilm")):
        for first, second in ((left, right), (right, left)):
            all_runs[first + "_" + second] = compare.combine(all_runs[first], all_runs[second])

    search_scores = {}
    for name, selected in all_runs.items():
        if set(selected) != set(key) or any(len(ids) > 2 for ids in selected.values()):
            raise ValueError(f"Retrieved IDs or two-passage limit changed: {name}")
        support = compare.support(selected, key)
        if support != {k: set(picks) == set(key[k]["evidence"]) for k, picks in selected.items()}:
            raise ValueError(f"SciFact support mismatch for {name}")
        search_scores[name] = {"selected": selected, **compare.pair_scores(support)}
    truncation_rate = {arm: {task: len(rows) / (len(rows) + by_arm[arm]["finish_counts"][task])
                             for task, rows in by_arm[arm]["truncated"].items()}
                       for arm in by_arm}
    return {"limit": limit, "calls": len(logs), "arms": by_arm,
            "truncation_rate": truncation_rate, "searches": search_scores,
            "textual_review": "see separate review of clarified and routed answers"}


results = {limit: run(limit) for limit in (160, 320)}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "local_comparison.json").write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
(OUT / "advice_reader_review.jsonl").write_text("".join(
    json.dumps(row, ensure_ascii=False) + "\n"
    for limit in results.values() for arm in ("plain", "checklist")
    for row in limit["arms"][arm]["raw_advice_review"]))
