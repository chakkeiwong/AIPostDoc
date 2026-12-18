"""Replay the December development comparison from tracked choices, pages and bank data."""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import subprocess

from collect_tool_outputs import ROOT, read_json, read_jsonl
from consistency_audit import reply_conflicts
from displayed_records import solve
from expand_pages import summarize
from ra_sources import check, compact
import report_copies
import report_transfer as report
from run_model import digest
import transfer
import transfer_worker as worker

RESULTS = ROOT / "docs/AIpostdoc/results/reuse_2026_12_18"
EXERCISES = ("fresh", "fresh-repair", "reserve", "reserve-repair", "reserve-balanced-first",
             "legacy", "legacy-repair")
ARMS = (*report.ARMS, "copies", "copies-repair", "followup")
STAGES = (*EXERCISES, *("report-" + arm for arm in ARMS))
PREP = "report-prep-04"


def recorded_hash(data):
    """The original prompt and score archives were saved using ra_chain.save."""
    return worker.text_hash(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def responses(rows, tasks, manifest):
    check(manifest["status"] == "complete" and manifest["attempts"] == len(rows) == len(tasks),
          "Incomplete replies")
    check(worker.text_hash("".join(compact(row) + "\n" for row in rows))
          == manifest["files"]["answers.jsonl"], "Changed reply archive")
    check(recorded_hash(tasks) == manifest["inputs_sha256"], "Changed prompts or display order")
    return [worker.validate_answer(row, task) for row, task in zip(rows, tasks, strict=True)]


def exercise_stage(stage, rows, manifest):
    bank = stage.split("-")[0]
    data = transfer.cases(bank, rotate_options="balanced" in stage)
    displays = [t for t, _, _ in data.values()]
    tasks = [transfer.export(t, stage.endswith("-repair")) for t in displays]
    predictions = [transfer.decode(t, selection)
                   for t, selection in zip(displays, responses(rows, tasks, manifest), strict=True)]
    scores = transfer.compare(data, predictions)
    rules = [r for name in transfer.BANKS[bank] for r in read_json(
        transfer.HERE / "banks" / name / "rules.json" if name else transfer.exercises.RULES)]
    for detail, prediction, calculation in zip(scores["details"], predictions, solve(displays, rules),
                                                strict=True):
        uid = detail["id"]
        task = data[uid][0]
        check(calculation["id"] == prediction["id"] == uid
              and all(calculation[k] == data[uid][1][k] for k in transfer.BASE), "Arithmetic disagrees")
        conditions = dict(claim=task["claim"], conclusions=task["choices"]["conclusion"])
        check(not reply_conflicts(data[uid][1], **conditions), "Inconsistent exercise reference")
        detail.update(observed=prediction, expected=data[uid][1], case_id=uid,
                      claim=task["claim"], passages=task["passages"], calculation=calculation,
                      conflicts=reply_conflicts(prediction, **conditions))
    return scores


def report_inputs(preparation, ranked, *, frozen=False):
    """Rebuild the displays without the ignored ResearchAssistant installation."""
    info = read_json(report.BANK)
    pdf = ROOT / info["pdf"]
    check(digest(pdf) == preparation["pdf_sha256"] == info["pdf_sha256"]
          and digest(report.BANK) == preparation["bank_sha256"]
          and digest(ROOT / info["copies"]) == preparation["copies_sha256"]
          and recorded_hash(ranked) == preparation["files"]["ranked_pages.json"],
          "Different document, bank or page rankings")
    pages = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True).split("\f")
    if not pages[-1].strip():
        pages.pop()
    pages = [page.strip() for page in pages]
    corpus_hash = worker.text_hash(json.dumps(pages, ensure_ascii=False) + "\n")
    check(len(pages) == info["expected_pages"] and all(pages)
          and corpus_hash == preparation["files"]["corpus_pages.json"],
          "Changed PDF text or page count, check the Poppler version")
    supplements = {} if frozen else read_json(report.BANK.with_name("source_audit.json"))
    for spec in supplements.values():
        for page, anchors in spec["anchors"].items():
            check(all(report.normalized(a) in report.normalized(pages[int(page)-1]) for a in anchors),
                  "Different alternative support on page " + page)
    orders = report.option_orders(info["topics"])
    tasks, keys, choices = {}, {}, {}
    for arm in report.ARMS:
        tasks[arm], keys[arm] = [], {}
        for topic in info["topics"]:
            choices[topic["id"]] = topic["choices"]
            for variant in topic["variants"]:
                shown = report.displayed_pages(topic, variant["id"], arm, ranked)
                order = orders[topic["id"] + "/" + variant["id"]]
                item, _, key = report.make_task(topic, variant, shown, pages, arm, order,
                                                info["document_label"])
                tasks[arm].append(item)
                keys[arm][item["id"]] = key
    for arm in ("copies", "copies-repair"):
        tasks[arm], keys[arm], copies = report_copies.prepare_inputs(info, pdf, arm == "copies-repair")
        choices.update({name: r["options"] for name, r in copies.items()})
    check(recorded_hash(tasks) == preparation["files"]["all_inputs.json"]
          and recorded_hash(keys) == preparation["files"]["frozen_cases.json"],
          "Different report prompts or keys, check the Poppler version")
    return tasks, keys, choices


def add_followup(tasks, keys, prior):
    """Replay each follow-up from its actual first answer and the supplied evidence prompt."""
    first = {row["case_id"]: row["observed"] for row in prior["details"]}
    supplied = {keys["supplied"][t["id"]]["case_id"]: t for t in tasks["supplied"]}
    tasks["followup"], keys["followup"] = [], {}
    for case_id in report.validate_followup_roster(read_json(report.BANK)):
        uid = sha256(("followup/" + case_id).encode()).hexdigest()
        source = supplied[case_id]
        tasks["followup"].append(dict(id=uid, case_id=case_id,
            prompt=report.followup_prompt(first[case_id], source["prompt"]), fields=source["fields"]))
        keys["followup"][uid] = keys["supplied"][source["id"]]


def report_stage(arm, rows, manifest, tasks, keys, choices):
    predictions = []
    for t, selection in zip(tasks, responses(rows, tasks, manifest), strict=True):
        key = keys[t["id"]]
        task = dict(id=t["id"], passages=key["displayed_pages"], choices=choices[key["topic"]],
                    choice_order=key["choice_order"])
        predictions.append(transfer.decode(task, selection))
    scores = report.score_predictions(arm, keys, predictions)
    check(recorded_hash(scores) == manifest["scores_sha256"]
          and recorded_hash(predictions) == manifest["predictions_sha256"], "Report scores changed")
    for detail, case in zip(scores["details"], keys.values(), strict=True):
        detail.update(expected=case["answer"] or case["decision_answer"],
                      citations=case["valid_citations"])
    return scores


def audited_keys(keys):
    """Check alternative page sets on the same displays, without modifying the frozen keys."""
    additional = read_json(report.BANK.with_name("source_audit.json"))
    topics = {t["id"]: t for t in read_json(report.BANK)["topics"]}
    updated = {}
    for uid, case in keys.items():
        topic = topics[case["topic"]]
        variant = next(v for v in topic["variants"] if v["id"] == case["variant"])
        patch = additional.get(case["topic"], {})
        full = report.source_groups(topic, variant["id"], full_review=True) + patch.get("full", [])
        paths = report.source_groups(topic, variant["id"], full_review=False)
        verdict = patch.get("decision_by_variant", {}).get(variant["id"], paths) + patch.get("decision", [])
        modified = dict(topic, support_groups_by_variant={variant["id"]: full},
                        decision_support_groups_by_variant={variant["id"]: verdict})
        answer = report.expected(modified, variant, case["displayed_pages"])
        check(answer["decision_answer"]["decision"] == case["decision_answer"]["decision"],
              "Audit changed the target verdict")
        updated[uid] = {**case, **answer}
        # The auxiliary screen ignores minimality, but requires evidence for a decision.
        updated[uid]["verdict_paths"] = [
            sorted(case["displayed_pages"].index(p) + 1 for p in group)
            for group in verdict + full if set(group) <= set(case["displayed_pages"])]
    return updated


def audit(stages, keys):
    for arm in (*report.ARMS, "followup"):
        name = "report-" + arm
        original = stages[name]
        revised = audited_keys(keys[arm])
        predictions = [dict(id=uid, **row["observed"])
                       for uid, row in zip(revised, original["details"], strict=True)]
        result = report.score_predictions(arm, revised, predictions)
        for detail, old, case in zip(result["details"], original["details"], revised.values(), strict=True):
            check(detail["case_id"] == old["case_id"], "Mismatched report cases")
            cited = detail["observed"]["evidence"]
            paths = case["verdict_paths"]
            support = any(set(p) <= set(cited) for p in paths) if paths else not cited
            decision_ok = "decision" not in detail["errors"]
            result["totals"]["overall"]["decision_with_support"] = (
                result["totals"]["overall"].get("decision_with_support", 0) + int(support and decision_ok))
            detail.update(expected=case["answer"] or case["decision_answer"], citations=case["valid_citations"],
                          decision_with_support=support and decision_ok, selection=old["selection"],
                          frozen_errors=old["errors"], frozen_citations=old["citations"])
        stages[name] = result
    return stages


def pairs(first, second):
    """Match by case even when a planned repair covers a subset of the first bank."""
    baseline = {row["case_id"]: row for row in first["details"]}
    ids = {row["case_id"] for row in second["details"]}
    check(len(baseline) == len(first["details"]) and len(ids) == len(second["details"])
          and ids <= baseline.keys(), "Unmatched or duplicate paired cases")
    result = {}
    for field in ("two", "six"):
        changes = Counter()
        for row in second["details"]:
            before, after = baseline[row["case_id"]][field], row[field]
            if before is None or after is None:
                changes["unscored"] += 1
            elif before and after:
                changes["kept_pass"] += 1
            elif before:
                changes["lost"] += 1
            elif after:
                changes["gained"] += 1
            else:
                changes["still_failed"] += 1
        result[field] = dict(changes)
    return result


def check_runs(manifests):
    """Check the common CPU comparison and charge each stage once."""
    runs = [manifests[name] for name in STAGES]
    end = 0
    for m in sorted(runs, key=lambda run: run["start"]):
        check(m["start"] >= end and m["elapsed_seconds"] > 0, "Overlapping or empty runs")
        end = m["start"] + m["elapsed_seconds"]
        check(end <= m["deadline"] <= worker.CUTOFF and m["environment"] == worker.ENV
              and m["weights"] == worker.WEIGHTS and m["decoding"] == worker.DECODING
              and m["model"] == worker.MODEL and m["threads"] == worker.THREADS
              and m["context"] == worker.CONTEXT and m["llama_cpp"] == "0.3.16",
              "Different runtime or late completion")
    check(sum(m["attempts"] for m in runs) <= worker.CALL_CAP
          and sum(m["elapsed_seconds"] for m in runs) <= worker.TIME_CAP, "Campaign over budget")


def replay(folder=RESULTS, *, frozen=False):
    manifests = read_json(folder / "manifests.json")
    check_runs(manifests)
    raw = read_jsonl(folder / "answers.jsonl")
    tasks, keys, choices = report_inputs(manifests[PREP], read_json(folder / "ranked_pages.json"),
                                        frozen=frozen)
    stages = {}
    start = 0
    for stage in STAGES:
        manifest = manifests[stage]
        end = start + manifest["attempts"]
        rows = raw[start:end]
        if stage in EXERCISES:
            scores = exercise_stage(stage, rows, manifest)
        else:
            arm = stage.removeprefix("report-")
            check(recorded_hash(manifests[PREP]) == manifest["report_prep_sha256"],
                  "Wrong report preparation")
            if arm == "followup":
                add_followup(tasks, keys, stages["report-withheld"])
            scores = report_stage(arm, rows, manifest, tasks[arm], keys[arm], choices)
        for d, row in zip(scores["details"], rows, strict=True):
            check(manifest["start"] <= row["finished"] <= manifest["start"] + manifest["elapsed_seconds"],
                  "Reply outside its run")
            d["selection"] = json.loads(row["answer"])
        stages[stage] = scores
        start = end
    check(start == len(raw), "Extra replies")
    if not frozen:
        audit(stages, keys)
    info = read_json(report.BANK)
    prompts = {t["id"] + "/" + v["id"]: v for t in info["topics"] for v in t["variants"]}
    copies = {c["id"]: c for c in read_json(ROOT / info["copies"])}
    for arm in ARMS:
        for row in stages["report-" + arm]["details"]:
            if arm.startswith("copies"):
                question = copies[row["topic"]]
                row["test_copy"] = question[row["variant"]]
            else:
                question = prompts[row["case_id"]]
            row.update(question=question["question"], claim=question["claim"])
            if arm == "followup":
                row["prior"] = next(d["observed"] for d in stages["report-withheld"]["details"]
                                    if d["case_id"] == row["case_id"])
            if row["full_evaluable"] and not arm.startswith("copies"):
                check(not reply_conflicts(row["expected"], gap_choices=report.MISSING),
                      "Inconsistent report reference")
                row["conflicts"] = reply_conflicts(row["observed"], gap_choices=report.MISSING)
    return stages


def context(row):
    if "calculation" in row:
        if row["calculation"]["missing_operands"]:
            return "missing_operand"
        return "incomplete_coverage" if row["expected"]["decision"] == "unestablished" else "decidable"
    if row["sufficient"]:
        return "full"
    return "verdict_only" if row["decision_supported"] else "missing"


def counts(rows):
    return dict(n=len(rows), decisions=sum("decision" not in r["errors"] for r in rows),
                exact_citations=sum("evidence" not in r["errors"] for r in rows),
                two=sum(r["two"] for r in rows), six=sum(r["six"] is True for r in rows),
                scorable=sum(r["six"] is not None for r in rows),
                abstentions=sum(r["observed"]["decision"] == "unestablished" for r in rows))


def contrasts(rows, variants):
    """Count correct pairs and triples. Wrong but identical answers do not demonstrate transfer."""
    groups = defaultdict(dict)
    for row in rows:
        group = groups[row["topic"]]
        check(row["variant"] not in group, "Duplicate variant")
        group[row["variant"]] = row
    check(all(set(group) == set(variants) for group in groups.values()), "Incomplete triple")
    result = {}
    base, paraphrase, change = variants
    for label, required in (("paraphrase", (base, paraphrase)), ("scope_change", (base, change)),
                            ("triple", variants)):
        subsets = [[group[v] for v in required] for group in groups.values()]
        eligible = [pair for pair in subsets if all(r["decision_supported"] for r in pair)]
        full = [pair for pair in eligible if all(r["sufficient"] for r in pair)]
        result[label] = dict(topics=len(groups), decisive=len(eligible), full_context=len(full),
                             decisions=sum(all("decision" not in r["errors"] for r in p) for p in eligible),
                             two=sum(all(r["two"] for r in p) for p in eligible),
                             six=sum(all(r["six"] for r in p) for p in full))
    return result


def revisions(stages):
    """Compare the fixed follow-up roster with its withheld and supplied first replies."""
    after = stages["report-followup"]["details"]
    ids = [r["case_id"] for r in after]

    def matched(arm):
        index = {r["case_id"]: r for r in stages["report-" + arm]["details"]}
        return [index[uid] for uid in ids]

    prior, supplied = matched("withheld"), matched("supplied")
    check(all(r["observed"] == a["prior"] and b["displayed_pages"] == a["displayed_pages"]
              and b["expected"] == a["expected"] and a["sufficient"]
              for r, b, a in zip(prior, supplied, after, strict=True)), "Different follow-up evidence")
    requested = [i for i, r in enumerate(prior)
                 if r["observed"]["next_check"] == report.MISSING["next_check"]]
    justified = [i for i in requested if report.followup_eligible(prior[i]["observed"], prior[i])]
    return dict(withheld=counts(prior), supplied_first=counts(supplied), followup=counts(after),
                after_request=counts([after[i] for i in requested]),
                after_justified_request=counts([after[i] for i in justified]))


def stage_summary(stages):
    output = {name: dict(scores["totals"]["overall"]) for name, scores in stages.items()}
    for name, scores in stages.items():
        rows = scores["details"]
        output[name]["by_context"] = {c: counts([r for r in rows if context(r) == c])
                                      for c in sorted({context(r) for r in rows})}
        if name in ("report-retrieved", "report-supplied"):
            output[name]["contrasts"] = contrasts(rows, ("base", "paraphrase", "scope"))
        elif name.startswith("report-copies"):
            output[name]["contrasts"] = contrasts(rows, report_copies.VARIANTS)
        reviewed = [r for r in scores["details"] if "conflicts" in r]
        if reviewed:
            flagged = [r for r in reviewed if r["conflicts"]]
            output[name]["consistency_warning"] = dict(
                assessed=len(reviewed), flagged=len(flagged),
                extra=sum(r["two"] and not r["six"] for r in flagged),
                full_pass=sum(r["six"] for r in flagged))
    for before, after in (("fresh", "fresh-repair"), ("reserve", "reserve-repair"),
                          ("reserve", "reserve-balanced-first"),
                          ("legacy", "legacy-repair"), ("report-copies", "report-copies-repair"),
                          ("report-retrieved", "report-supplied"), ("report-supplied", "report-followup")):
        output[after]["paired_with_" + before] = pairs(stages[before], stages[after])
    output["report-followup"]["matched"] = revisions(stages)
    return output


def case_table(stages):
    """Citation numbers are one-based positions in the displayed order, including for report pages."""
    stream = StringIO()
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(("stage", "row", "topic", "case_id", "context", "displayed_pages", "verdict",
                     "expected", "positions", "valid_sets", "two", "six", "errors", "warnings"))
    for stage, scores in stages.items():
        for i, row in enumerate(scores["details"], 1):
            obs, key = row["observed"], row["expected"]
            writer.writerow((stage, i, row["topic"], row["case_id"], context(row),
                             compact(row.get("displayed_pages", [])), obs["decision"], key["decision"],
                             compact(obs["evidence"]), compact(row.get("citations", [key["evidence"]])),
                             int(row["two"]), "NA" if row["six"] is None else int(row["six"]),
                             ",".join(row["errors"]) or "none",
                             (",".join(row["conflicts"]) or "none") if "conflicts" in row else "NA"))
    return stream.getvalue()


def verify_pages(folder):
    metadata = read_json(folder / "manifests.json")
    pages = read_json(folder / "pages.json")
    check(recorded_hash(pages) == metadata["pages-02"]["scores_sha256"]
          and recorded_hash({o: pages[o] for o in ("forward", "reverse")})
          == metadata["pages-01"]["scores_sha256"], "Changed page data")
    for order in pages.values():
        for row in order["rows"].values():
            for method in row["methods"].values():
                matches = {index for p in method["pages"] for index in row["audit_only"].get(str(p), [])}
                check(method["matches"] == sorted(matches) and all(0 <= i < row["total"] for i in matches),
                      "Wrong passage matches for selected pages")
        check(summarize(order["rows"]) == order["summary"], "Different page totals")
    return {name: obj["summary"] for name, obj in pages.items()}


def publish(folder):
    """Export the exact small, label-only model outputs. No prompts or paper text."""
    folder.mkdir(exist_ok=False)
    home = worker.HOME
    manifests = {stage: read_json(home / (stage + "-01") / "manifest.json") for stage in STAGES}
    for stage in (PREP, "pages-01", "pages-02"):
        manifests[stage] = read_json(home / stage / "manifest.json")
    worker.save(folder / "manifests.json", manifests)
    (folder / "answers.jsonl").write_bytes(b"".join(
        (home / (stage + "-01") / "answers.jsonl").read_bytes() for stage in STAGES))
    worker.save(folder / "ranked_pages.json", read_json(home / PREP / "ranked_pages.json"))
    (folder / "pages.json").write_text(json.dumps(read_json(home / "pages-02/scores.json")) + "\n")
    stages = replay(folder)
    for stage in EXERCISES:
        scores = stages[stage]
        original = read_json(home / (stage + "-01") / "scores.json")
        details = [{k: row[k] for k in ("id", "topic", "two", "six", "errors")}
                   for row in scores["details"]]
        check(transfer.replay_scores(dict(totals=scores["totals"], details=details), original),
              "Changed exercise scores")
    verify_pages(folder)
    (folder / "cases.tsv").write_text(case_table(stages), encoding="utf-8")
    worker.save(folder / "summary.json", stage_summary(stages))
    worker.save(folder / "frozen_summary.json", stage_summary(replay(folder, frozen=True)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export-dir", type=Path, help="Create a new evidence directory from local archives")
    parser.add_argument("--frozen", action="store_true", help="Replay the unamended citation keys")
    parser.add_argument("--stage", choices=STAGES, help="Show every case, selected answer and applicable key")
    args = parser.parse_args()
    folder = args.export_dir or RESULTS
    if args.export_dir:
        publish(folder)
    stages = replay(folder, frozen=args.frozen)
    totals = stage_summary(stages)
    if not args.frozen:
        check(case_table(stages) == (folder / "cases.tsv").read_text(encoding="utf-8"), "Changed case table")
    check(totals == read_json(folder / ("frozen_summary.json" if args.frozen else "summary.json")), "Changed summary")
    pages = verify_pages(folder)
    print(json.dumps(stages[args.stage] if args.stage else dict(stages=totals, page_sets=pages),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
