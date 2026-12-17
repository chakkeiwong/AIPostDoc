"""Compare two-field and full review on identical first responses."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path

from collect_tool_outputs import HERE, read_json
from ra_chain import save
from ra_sources import check
import review_exercises as exercises
import transfer_worker as worker

BANKS = {"fresh": ["transfer"], "legacy": ["scope", "measurement", None], "reserve": ["reserve"]}
REPAIR = ("Identify the decisive records first. Which quantity does the condition restrict? "
          "Distinguish missing evidence from a negative finding. Choose the underlying reason, "
          "then judge the exact claim, accounting for negation. Keep the conclusion about the "
          "records unchanged if the question is reversed.")
REPAIR_ORDER = ("evidence", "rationale", "qualification", "decision", "next_check", "conclusion")
BASE = ("decision", "evidence")


def cases(bank):
    """Only task objects go into the prompt. Preserve provenance for scoring separately."""
    output = {}
    for folder in BANKS[bank]:
        path = HERE / "banks" / folder if folder else None
        rules = read_json(path / "rules.json" if path else exercises.RULES)
        if path:
            tasks, key = exercises.load_cases(path)
        else:
            # Preserve the old survey inputs. State the converse explicitly for this study.
            questions = read_json(exercises.INPUTS / "questions.json")
            for question in questions:
                if question["id"] in ("trends_a", "trends_b"):
                    question["passages"][1] += " Otherwise it permits moving to the other checks."
            tasks, key = exercises.build(rules, questions, read_json(exercises.INPUTS / "key.json"))
        exercises.controls(tasks, key)
        topics = {claim: r["id"] for r in rules for claim in r["claims"]}
        check(len(topics) == 2 * len(rules), "Ambiguous topic")
        for uid, task in tasks.items():
            check(uid not in output, "Repeated exercise")
            output[uid] = (task, key[uid], topics[task["claim"]])
    return output


def choices(task):
    positions = range(1, len(task["passages"])+1)
    evidence = {"+".join(map(str, part)): list(part) for n in range(len(positions)+1)
                for part in combinations(positions, n)}
    evidence["none"] = evidence.pop("")
    return dict(decision={d: d for d in exercises.OPPOSITE}, evidence=evidence,
                **{k: {chr(65+i): text for i, text in enumerate(options)}
                   for k, options in task["choices"].items()})


def export(task, repair):
    table = choices(task)
    fields = REPAIR_ORDER if repair else exercises.FIELDS
    lines = ["Use only these records. Judge the claim as supported, contradicted or unestablished.",
             "For evidence, cite all available decisive records by number, even if one is missing. "
             "Use + between numbers in ascending order or none if no decisive record is available.",
             "Choose one letter per remaining field. If a required record is missing, name the gap "
             "and request it. Otherwise give the limit on inference even if the outcome is uncertain. "
             "Give the underlying finding as the conclusion."]
    if repair:
        lines.append(REPAIR)
    lines.extend(["Claim: " + task["claim"], "Records:"])
    lines.extend(f"{i}. {p}" for i, p in enumerate(task["passages"], 1))
    for name in task["choices"]:
        lines.append(name + ":")
        lines.extend(f"{k}. {text}" for k, text in table[name].items())
    lines.append("Return one JSON object in this order: " + ", ".join(fields) + ".")
    prompt = "\n".join(lines)
    check(not any(x in prompt for x in (task["id"], "reference_answer", "<|im_start|>", "<|im_end|>")),
          "Unexpected metadata or delimiter")
    return dict(id=task["id"], prompt=prompt, fields={k: list(table[k]) for k in fields})


def decode(task, selection):
    table = choices(task)
    check(selection.keys() == table.keys(), "Wrong answer fields")
    return dict(id=task["id"], **{k: table[k][v] for k, v in selection.items()})


def compare(data, predictions):
    key = {uid: answer for uid, (_, answer, _) in data.items()}
    issues = exercises.score(predictions, key)
    details = []
    totals = defaultdict(Counter)
    for uid, (_, answer, topic) in data.items():
        failures = issues.get(uid, [])
        pair = not set(BASE).intersection(failures)
        for group in (topic, "overall"):
            totals[group].update(dict(n=1, two=int(pair), six=int(not failures),
                                      extra=int(pair and bool(failures)),
                                      abstentions=int(answer["decision"] == exercises.UNKNOWN),
                                      justified=int(answer["decision"] == exercises.UNKNOWN and not failures)))
            totals[group].update(failures)
        details.append(dict(id=uid, topic=topic, two=pair, six=not failures, errors=failures))
    return dict(totals=dict(totals), details=details)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", choices=BANKS)
    parser.add_argument("directory", type=Path, help="New run directory or saved run for replay")
    parser.add_argument("--generate", action="store_true", help="Start bounded local inference")
    parser.add_argument("--repair", action="store_true", help="Separate evidence-first condition")
    args = parser.parse_args()
    folder = args.directory.resolve()
    stage = args.bank + ("-repair" if args.repair else "-first")
    data = cases(args.bank)
    tasks = [export(task, args.repair) for task, _, _ in data.values()]
    if args.generate:
        worker.launch(folder, stage, tasks)
    rows = worker.verify(folder, stage, tasks)
    predictions = [decode(data[r["id"]][0], json.loads(r["answer"])) for r in rows]
    report = compare(data, predictions)
    for name, value in (("predictions.json", predictions), ("scores.json", report)):
        if args.generate:
            save(folder / name, value)
        check(value == read_json(folder / name), "Replay differs from " + name)
    print(json.dumps(report["totals"], indent=2))


if __name__ == "__main__":
    main()
