"""Test original, paraphrased and counterfactual passages under one fixed claim."""
from hashlib import sha256
import json
import subprocess

from collect_tool_outputs import ROOT, read_json
from ra_sources import check
from run_model import digest
import transfer
import transfer_worker as worker

VARIANTS = ("original", "paraphrase", "reversal")


def build(copies, raw_pages, repair=False):
    tasks, cases, registry = [], {}, {}
    for row in copies:
        topic, page = row["id"], row["page"]
        check(topic not in registry and 1 <= page <= len(raw_pages), "Invalid copy topic or page")
        registry[topic] = row
        check(row["original"] in " ".join(raw_pages[page-1].split()), "Original excerpt changed")
        check(len({row[v] for v in VARIANTS}) == 3 and row["decision"] in
              ("supported", "contradicted"), "Copy variants need a decidable contrast")
        if repair and not row.get("repair"):
            continue
        options = row["options"]
        check(set(options) == set(transfer.exercises.FIELDS[2:]) and
              all(len(set(v)) == len(v) == 2 for v in options.values()), "Expected two readings")
        # Same option order for every version of a topic, independent of the wording.
        order = {}
        for field in options:
            ranking = sorted((c["id"] for c in copies), key=lambda name:
                             sha256(f"copy/{name}/{field}".encode()).digest())
            order[field] = [0, 1] if ranking.index(topic) % 2 == 0 else [1, 0]
        for variant in VARIANTS:
            name = topic + "/" + variant
            uid = sha256(f"copy/{name}/{repair}".encode()).hexdigest()
            task = dict(id=uid, question=row["question"], claim=row["claim"],
                        passages=["Test copy. The passage may be edited. Judge only this text.\n"
                                  + row[variant]], choices=options, choice_order=order)
            tasks.append(transfer.export(task, repair))
            reversed_scope = variant == "reversal"
            decision = row["decision"]
            if reversed_scope:
                decision = transfer.exercises.OPPOSITE[decision]
            pair = dict(decision=decision, evidence=[1])
            answer = {**pair, **{k: v[int(reversed_scope)] for k, v in options.items()}}
            cases[uid] = dict(topic=topic, variant=variant, case_id=name, displayed_pages=[page],
                              decision_supported=True, sufficient=True, full_evaluable=True,
                              answer=answer, decision_answer=pair, valid_citations=[[1]],
                              choice_order=order)
    return tasks, cases, registry


def prepare_inputs(info, pdf, repair=False):
    path = ROOT / info["copies"]
    raw = subprocess.check_output(["pdftotext", "-raw", str(pdf), "-"], text=True).split("\f")
    return build(read_json(path), raw, repair)


def run(prep, repair, generate, attempt, verify_preparation, score_predictions):
    meta, info, _, _ = verify_preparation(prep, None)
    pdf = ROOT / info["pdf"]
    tasks, cases, topics = prepare_inputs(info, pdf, repair)
    arm = "copies-repair" if repair else "copies"
    check(tasks == read_json(prep / "all_inputs.json")[arm]
          and cases == read_json(prep / "frozen_cases.json")[arm], "Edited inputs changed")
    stage = f"report-{arm}-{attempt:02d}"
    folder = worker.HOME / stage
    if generate:
        worker.launch(folder, stage, tasks)
    rows = worker.verify(folder, stage, tasks)
    predictions = []
    for row in rows:
        case = cases[row["id"]]
        puzzle = dict(id=row["id"], choices=topics[case["topic"]]["options"],
                      choice_order=case["choice_order"], passages=[""])
        predictions.append(transfer.decode(puzzle, json.loads(row["answer"])))
    scores = score_predictions(arm, cases, predictions)
    m = read_json(folder / "manifest.json")
    if generate:
        worker.save(folder / "predictions.json", predictions)
        worker.save(folder / "scores.json", scores)
        m.update(report_prep=str(prep.relative_to(worker.ROOT)),
                 report_prep_sha256=digest(prep / "manifest.json"),
                 predictions_sha256=digest(folder / "predictions.json"),
                 scores_sha256=digest(folder / "scores.json"))
        worker.save(folder / "manifest.json", m)
    check(m["report_prep_sha256"] == digest(prep / "manifest.json")
          and predictions == read_json(folder / "predictions.json")
          and scores == read_json(folder / "scores.json"), "Copy replay changed")
    print(json.dumps(scores["totals"], indent=2))
