"""Reconstruct the evidence and scores for the reasoning study, without model weights."""

import argparse
from collections import Counter, defaultdict
from contextlib import contextmanager
import csv
from io import StringIO
import json
from pathlib import Path

from collect_tool_outputs import ROOT, read_json, read_jsonl
from consistency_audit import reply_conflicts
from ra_chain import save, text_hash
from ra_sources import check, compact
import reasoning as study
import reasoning_audit
from reasoning_controls import station_audit
from reasoning_cases import BANK, apply_labels, checked_cases, classify
import reasoning_format
import reasoning_facts as facts
from replay_review import recorded_hash
from review_exercises import UNKNOWN
import transfer
import transfer_worker as worker

ARCHIVE = ROOT / "docs/AIpostdoc/results/reasoning_2026_12_18"
FULL = {"A", "B", "system", "history", "neutral", "focused"}
SHORT = {"short", "short-system", "open"}


def sizes_hash(tasks, raw):
    """Reconstruct the original serialized chat and recorded usage without a tokenizer."""
    sizes = {}
    for (t, _, _), r in zip(tasks, raw, strict=True):
        message = reasoning_format.serialized({"system": "", **t})
        entry = dict(prompt_sha256=text_hash(t["prompt"]), prompt_tokens=r["usage"]["prompt_tokens"],
                     chatml_sha256=text_hash(message))
        if "system" in t:
            entry = {k: entry[k] for k in ("prompt_tokens", "chatml_sha256", "prompt_sha256")}
        sizes[t["id"]] = {"first": entry}
    return recorded_hash(sizes)


def paper_editions():
    expected = {}
    for name, data in read_json(BANK / "papers.json")["sources"].items():
        manifest = read_json(BANK.parent / data["bank"] / "source_manifest.json")
        source, = (s for s in manifest["sources"] if s["source_id"] == data["id"])
        expected[name] = dict(source=data["id"], edition=source["sha256"], commit=manifest["commit"],
                              checked_pages=sorted(map(int, data["anchors"])))
    return expected


def stage_rows(stage, tasks, raw, m):
    """Validate every recorded answer and the order of inputs, including actual prior replies."""
    check(m["status"] == "complete" and m["stage"] == stage and
          len(tasks) == len(raw) == m["attempts"], "Missing stage or incomplete responses")
    check(m["model"] == worker.MODEL and m["weights"] == worker.WEIGHTS and
          m["environment"] == worker.ENV and m["threads"] == worker.THREADS and
          m["context"] == worker.CONTEXT and m["chat"] == "chatml" and
          m["decoding"] == worker.DECODING and m["llama_cpp"] == "0.3.16", "Different runtime")
    check(recorded_hash([t for t, _, _ in tasks]) == m["inputs_sha256"], "Changed inputs")
    check(text_hash("".join(compact(row)+"\n" for row in raw)) ==
          m["files"]["answers.jsonl"], "Changed replies")
    check(text_hash("".join(row["id"]+"\n" for row in raw)) ==
          m["files"]["attempts.log"], "Changed call sequence")
    check(sizes_hash(tasks, raw) == m["files"]["sizes.json"], "Different chat or usage")
    if stage in ("papers", "papers-focused", "papers-short", "paper-facts"):
        check(m["sources"]["papers"] == paper_editions(), "Different paper editions")
    if stage == "restore":
        sizes = [r["usage"]["prompt_tokens"] for r in raw]
        check(sizes[::2] == sizes[1::2], "Unmatched control lengths")
    grades = study.grade(tasks, raw)
    check(recorded_hash(grades) == m["scores_sha256"], "Different replay scores")
    for i, ((t, c, arm), r, score) in enumerate(zip(tasks, raw, grades, strict=True), 1):
        check(m["start"] <= r["finished"] <= m["start"]+m["elapsed_seconds"]
              and r["seconds"] > 0, "Invalid response timing")
        selected = (reasoning_format.selection(t, r) if stage in reasoning_format.FORMATS
                    else worker.validate_answer(r, t))
        if arm in FULL:
            observed = transfer.decode(c["task"], selected)
            observed.pop("id")
        else:
            observed = selected
        expected = c.get("expected")
        if arm == "E":
            expected = {f"r{k}": v for k, v in c["labels"].items()}
        if arm in SHORT:
            expected = dict(decision=expected["decision"])
        warnings = []
        if arm in FULL:
            conditions = dict(claim=c["task"]["claim"], conclusions=c["task"]["choices"]["conclusion"])
            check(not reply_conflicts(expected, **conditions), "Inconsistent review key")
            warnings = reply_conflicts(observed, **conditions)
        elif arm == "propagation":
            check(not reasoning_audit.draw_conflicts(expected), "Inconsistent report key")
            warnings = reasoning_audit.draw_conflicts(observed)
        rules = [label for label in c.get("labels", {}).values() if label.startswith("rule_")]
        yield dict(score, stage=stage, row=i, prompt=t["prompt"], observed=observed, warnings=warnings,
                   passages=c["task"].get("passages"), claim=c["task"].get("claim"),
                   rule=rules[0] if len(rules) == 1 else None,
                   expected=expected, previous=c.get("previous"), state=c["state"],
                   phrasing=c.get("phrasing"), reverse=c.get("reverse"), negative=c.get("negative"),
                   assignment=c.get("assignment"), usage=r["usage"], raw=r["answer"])


def paired(left, right, fields):
    """Count what changed across arms on the exact same questions."""
    l = {r["case"]: r for r in left}
    r = {v["case"]: v for v in right}
    check(len(l) == len(left) and len(r) == len(right) and l.keys() == r.keys(), "Unpaired rows")
    result = Counter(kept=0, lost=0, gained=0, neither=0)
    for uid, a in l.items():
        b = r[uid]
        check(all(a["expected"][k] == v for k, v in b["expected"].items()), "Unmatched expectations")
        first, second = (not set(x["errors"]).intersection(fields) for x in (a, b))
        result[("kept" if second else "lost") if first else ("gained" if second else "neither")] += 1
    return dict(result)


def totals(rows):
    counts = dict(n=len(rows), exact=sum(not r["errors"] for r in rows),
                  errors=dict(Counter(e for r in rows for e in r["errors"])))
    if not rows:
        return counts
    arm = rows[0]["arm"]
    if arm in FULL or arm == "propagation":
        counts["consistency"] = dict(
            flagged=sum(bool(r["warnings"]) for r in rows),
            false_flags=sum(bool(r["warnings"]) and not r["errors"] for r in rows),
            unflagged_action_only=sum(not r["warnings"] and r["errors"] == ["next_check"] for r in rows),
            unflagged_other_errors=sum(not r["warnings"] and r["errors"] not in ([], ["next_check"])
                                       for r in rows))
    if arm in FULL | SHORT:
        counts.update(decisions=sum("decision" not in r["errors"] for r in rows),
                      abstained=sum((r["observed"] or {}).get("decision") == UNKNOWN for r in rows),
                      required_abstention=sum(r["expected"]["decision"] == UNKNOWN for r in rows),
                      unsupported=sum(r["expected"]["decision"] == UNKNOWN and r["observed"] is not None
                                      and r["observed"]["decision"] != UNKNOWN for r in rows))
    if arm in FULL:
        counts.update(citations=sum("evidence" not in r["errors"] for r in rows),
                      both=sum(not set(transfer.BASE).intersection(r["errors"]) for r in rows),
                      action_only=sum(r["errors"] == ["next_check"] for r in rows),
                      substantive=sum(not r["errors"] and r["expected"]["decision"] != UNKNOWN
                                      for r in rows))
    return counts


def certify_labels(topic, passages, labels):
    """Return whether labels match the independent parser for this display."""
    try:
        parsed = classify(topic, passages)
    except ValueError:
        return False
    return labels == parsed


def label_results(topic_id, rows, method):
    """Apply an operation and gate it on an independent display parse.

    ``valid`` means that the extracted labels were syntactically usable.  It
    does not mean that they describe the displayed records.  ``certified``
    compares the labels with the checked parser for this deliberately bounded
    language.  A caller that needs a safe automatic answer must require
    ``safe``.  Keeping the two fields separate preserves extraction errors as
    evidence instead of turning them into abstentions that look justified.
    """
    topic = read_json(BANK / (topic_id+".json"))
    inputs = {r["case"]: r for r in rows}
    instances = checked_cases(topic)
    if method == "single":
        lookup = {c["sentence"]: inputs[c["task"]["id"]]["observed"]["record"]
                  for _, c, _ in study.design("single" if topic_id == "port" else "observatory-single")}
    elif method == "roles":
        lookup = facts.collect(topic_id+"-roles", rows)
    elif method == "E":
        lookup = {tuple(c["task"]["passages"]): inputs[c["task"]["id"]]["observed"]
                  for _, c, _ in study.design("extract")}
    else:
        check(method == "C", "Unknown method")
    output = []
    for c in instances:
        passages = c["task"]["passages"]
        if method == "roles":
            try:
                labels = {i: facts.role_label(lookup[s], topic.get("assignment_label", "cargo_"))
                          for i, s in enumerate(passages, 1)}
            except ValueError:
                labels = {}
        elif method == "single":
            labels = {i: lookup[s] for i, s in enumerate(passages, 1)}
        elif method == "E":
            labels = {int(k[1:]): v for k, v in lookup[tuple(passages)].items()}
        else:
            labels = c["labels"]
        certified = certify_labels(topic, passages, labels)
        try:
            computed = apply_labels(labels, c["negative"], topic.get("assignment_label", "cargo_"))
        except ValueError:
            computed = {}
        output.append(dict(case=c["task"]["id"], valid=bool(computed), certified=certified,
                           safe=bool(computed) and certified,
                           all_labels=labels == c["labels"],
                           decision=computed.get("decision") == c["expected"]["decision"],
                           evidence=computed.get("evidence") == c["expected"]["evidence"],
                           predicted=computed, labels=labels))
    return output


def by_arm(data):
    arms = defaultdict(list)
    for row in data:
        arms[row["topic"]+"/"+row["arm"]].append(row)
    return arms


def paper_totals(rows):
    return dict(n=len(rows), **{name: sum(r[name] for r in rows)
                               for name in ("valid", "decision", "evidence", "procedures")},
                both=sum(r["decision"] and r["evidence"] for r in rows),
                complete_trace=sum(r["decision"] and r["evidence"] and r["procedures"] for r in rows))


def report_triples(rows):
    """Separate correct propagation from a merely invariant (possibly wrong) reply."""
    out = []
    for order in (0, 1):
        by_state = {r["state"]: r for r in rows if r["reverse"] == order}
        a, b, c, d = (by_state[k] for k in ("original", "paraphrase", "changed", "omitted"))
        affected = [k for k in a["expected"] if a["expected"][k] != c["expected"][k]]
        fixed = [k for k in a["expected"] if k not in affected]
        out.append(dict(order=order, same_on_paraphrase=a["observed"] == b["observed"],
                        changed_correctly=all(not set(affected).intersection(r["errors"]) for r in (a,b,c)),
                        invariants_correct=all(not set(fixed).intersection(r["errors"]) for r in (a,b,c)),
                        triple=all(not r["errors"] for r in (a,b,c)), omission=not d["errors"]))
    return out


def matched_variants(rows):
    """Require correctness on both members, including reversals and changed assignments."""
    axes = ["state", "negative", "phrasing", "reverse", "assignment"]
    result = {}
    for axis in axes[1:]:
        if len({r[axis] for r in rows}) != 2:
            continue
        pairs = defaultdict(list)
        for r in rows:
            if axis == "assignment" and r["state"] not in ("target", "other"):
                continue
            # Hold the visible requirement fixed as the assignment changes.
            state = r["rule"] if axis == "assignment" else r["state"]
            check(state is not None, "Missing requirement on a decidable display")
            pairs[tuple(state if a == "state" else r[a] for a in axes if a != axis)].append(r)
        check(all(len(pair) == 2 and pair[0][axis] != pair[1][axis] for pair in pairs.values()),
              "Unpaired variant")
        result[axis] = dict(n=len(pairs),
            decisions=sum(all("decision" not in r["errors"] for r in pair) for pair in pairs.values()),
            exact=sum(all(not r["errors"] for r in pair) for pair in pairs.values()))
    return result


def summarize(data):
    groups = by_arm(data)
    results, contrasts, applied = {}, {}, {}
    for key, rows in groups.items():
        results[key] = dict(total=totals(rows), by_state={
            state: totals([r for r in rows if r["state"] == state])
            for state in sorted({r["state"] for r in rows})})
        if rows[0]["arm"] in FULL | SHORT and {r["state"] for r in rows} >= {"target", "other"}:
            results[key]["pairs"] = matched_variants(rows)
        elif key.startswith("papers/") and rows[0]["arm"] in FULL | SHORT:
            results[key]["pairs"] = matched_variants(rows)
    for topic, change in (("port", "B"), ("observatory", "B"), ("coverage", "B"),
                          ("papers", "focused"), ("papers", "short"), ("port", "system"), ("port", "short"),
                          ("port", "short-system"), ("port", "open"), ("port", "history"),
                          ("port", "neutral")):
        name = topic+"/"+change
        if name not in groups or topic+"/A" not in groups:
            continue
        targets = {v["case"] for v in groups[name]}
        baseline = [r for r in groups[topic+"/A"] if r["case"] in targets]
        metrics = {"decision": ("decision",)}
        if change in FULL:
            metrics.update(both=transfer.BASE, complete=transfer.exercises.FIELDS)
        contrasts[name] = {k: paired(baseline, groups[name], fields) for k, fields in metrics.items()}
    for topic in ("port", "observatory"):
        for method in ("C", "E", "single", "roles"):
            key = topic+"/"+method
            if key not in groups and method != "C":
                continue
            calc = label_results(topic, groups.get(key, []), method)
            applied[key] = dict(n=len(calc), **{f: sum(r[f] for r in calc)
                                 for f in ("valid", "certified", "safe", "all_labels", "decision", "evidence")},
                                both=sum(r["decision"] and r["evidence"] for r in calc))
    for left, right in (("short", "short-system"), ("short", "open"), ("system", "short-system")):
        if "port/"+left in groups and "port/"+right in groups:
            new = groups["port/"+right]
            ids = {r["case"] for r in new}
            old = [r for r in groups["port/"+left] if r["case"] in ids]
            contrasts[f"port/{left}_to_{right}"] = paired(old, new, ("decision",))
    if "papers/facts" in groups:
        computed = facts.paper_composition(groups["papers/facts"])
        applied["papers/facts"] = {"all": paper_totals(computed),
            "by_state": {state: paper_totals([r for r in computed if r["state"] == state])
                         for state in sorted({r["state"] for r in computed})}}
    if "fictional/facts" in groups:
        computed = facts.name_pairs(groups["fictional/facts"])
        applied["fictional/facts"] = dict(n=len(computed), valid=sum(r["valid"] for r in computed),
                                          exact=sum(r["exact"] for r in computed),
                                          decisions=sum(r["decision"] for r in computed))
    if "report/propagation" in groups:
        full = groups["report/propagation"]
        contrasts["report"] = report_triples(full)
        if "report/facts" in groups:
            computed = facts.report_composition(groups["report/facts"], full)
            derived = list(computed[0]["expected"])[:4]
            applied["report/facts"] = dict(n=len(computed), exact=sum(not r["errors"] for r in computed),
                all_facts=sum(r["all_facts"] for r in computed),
                first_four=sum(r["derived_correct"] for r in computed),
                original_first_four=sum(r["original_correct"] for r in computed),
                first_four_changes=paired(full, computed, derived),
                all_changes=paired(full, computed, computed[0]["expected"]),
                triples=report_triples(computed))
    if "port/history" in groups:
        before = {r["case"]: r for r in groups["port/A"]}
        history = groups["port/history"]
        contrasts["history_vs_neutral"] = {
            "decision": paired(groups["port/neutral"], history, ("decision",)),
            "complete": paired(groups["port/neutral"], history, transfer.exercises.FIELDS)}
        previous = {r["previous"] for r in history}
        check(len(previous) == 8 and all(before[p]["state"] == "absent" for p in previous),
              "Missing initial attempt")
        contrasts["revision"] = dict(omissions=totals([before[p] for p in sorted(previous)]))
        for arm in ("history", "neutral"):
            pairs = [[r for r in groups["port/"+arm] if r["previous"] == p] for p in sorted(previous)]
            check(all({r["state"] for r in pair} == {"target", "other"} and len(pair) == 2
                      for pair in pairs), "Unpaired restorations")
            contrasts["revision"][arm] = dict(
                both_decisions=sum(all("decision" not in r["errors"] for r in pair) for pair in pairs),
                both_complete=sum(all(not r["errors"] for r in pair) for pair in pairs),
                initial_and_both=sum(not before[pair[0]["previous"]]["errors"] and
                                     all(not r["errors"] for r in pair) for pair in pairs))
    return dict(groups=results, comparisons=contrasts, rules=applied, construction=reasoning_audit.audit(),
                stations=station_audit(), recurrences=reasoning_audit.report_audit())


def traces(rows):
    """Expose every inference and the primitive answers that supplied it."""
    arms = by_arm(rows)
    out = {}
    for topic in ("port", "observatory"):
        for method in ("C", "E", "single", "roles"):
            name = topic+"/"+method
            if name in arms or method == "C":
                out[name] = label_results(topic, arms.get(name, []), method)
    if "fictional/facts" in arms:
        out["fictional/facts"] = facts.name_pairs(arms["fictional/facts"])
    out["papers/facts"] = facts.paper_composition(arms["papers/facts"])
    out["report/facts"] = facts.report_composition(arms["report/facts"], arms["report/propagation"])
    return out


def case_table(rows):
    table = StringIO()
    out = csv.writer(table, delimiter="\t", lineterminator="\n")
    fields = ("stage", "row", "topic", "state", "arm", "case", "assignment", "phrasing", "reverse", "negative")
    out.writerow((*fields, "decision", "expected", "positions", "valid_positions", "errors", "warnings"))
    for r in rows:
        answer = r["observed"] or {}
        out.writerow([*(r[k] for k in fields), answer.get("decision"), r["expected"].get("decision"),
                      compact(answer.get("evidence")), compact(r["expected"].get("evidence")),
                      ",".join(r["errors"]) or "none", ",".join(r["warnings"]) or "none"])
    return table.getvalue()


def reconstruct(manifests, answers, padding):
    check(set(manifests) == set(answers), "Stage mismatch")
    data = []
    elapsed = attempts = end = 0
    for stage, m in sorted(manifests.items(), key=lambda x: x[1]["start"]):
        check(m["start"] >= end and m["elapsed_seconds"] > 0, "Overlapping runs")
        end = m["start"] + m["elapsed_seconds"]
        check(end <= m["deadline"] <= study.CUTOFF and m["calls_available"] == study.CAP-attempts
              and abs(m["seconds_available"] - (study.LIMIT-elapsed)) < 0.001, "Budget mismatch")
        elapsed += m["elapsed_seconds"]
        attempts += m["attempts"]
        check(attempts <= study.CAP and elapsed <= study.LIMIT, "Budget exceeded")
        prior = answers["pilot"] + answers["port"] if stage == "restore" else []
        tasks = study.design(stage, prior, padding)
        data.extend(stage_rows(stage, tasks, answers[stage], m))
    return data


def original(stages):
    manifests, answers, padding = {}, {}, {}
    for stage in stages:
        found = [p.parent for p in study.HOME.glob(stage+"-*/manifest.json")
                 if read_json(p)["status"] == "complete" and read_json(p)["stage"] == stage]
        check(len(found) == 1, "Need one complete run for "+stage)
        folder = found[0]
        m = read_json(folder / "manifest.json")
        if stage == "restore":
            padding = read_json(folder / "padding.json")
        tasks = study.design(stage, answers.get("pilot", [])+answers.get("port", []), padding)
        engine = reasoning_format if stage in reasoning_format.FORMATS else worker
        answers[stage] = engine.verify(folder, stage, [t for t, _, _ in tasks])
        manifests[stage] = dict(m, scores_sha256=study.digest(folder / "scores.json"))
    return manifests, answers, padding


def report(manifests, answers, padding):
    data = reconstruct(manifests, answers, padding)
    summary = summarize(data)
    summary["stage_costs"] = {k: dict(calls=m["attempts"], seconds=round(m["elapsed_seconds"], 2),
        prompt_tokens=sum(r["usage"]["prompt_tokens"] for r in answers[k]),
        answer_tokens=sum(r["usage"]["completion_tokens"] for r in answers[k])) for k, m in manifests.items()}
    summary.update(replies=len(data), seconds=round(sum(m["elapsed_seconds"] for m in manifests.values()), 2))
    return data, summary, case_table(data)


@contextmanager
def study_settings():
    names = ("HOME", "PLAN", "RESULT", "TIME_CAP", "CALL_CAP", "CUTOFF")
    previous = {key: getattr(worker, key) for key in names}
    try:
        study.configure()
        yield
    finally:
        for key, value in previous.items():
            setattr(worker, key, value)


def export(directory, stages=study.STAGES):
    with study_settings():
        m, a, pad = original(stages)
    rows, summary, table = report(m, a, pad)
    directory.mkdir(parents=True, exist_ok=False)
    save(directory / "manifests.json", m)
    save(directory / "padding.json", pad)
    with (directory / "answers.jsonl").open("x") as output:
        for stage, entries in a.items():
            for row in entries:
                print(compact(dict(stage=stage, **row)), file=output)
    save(directory / "summary.json", summary)
    (directory / "cases.tsv").write_text(table)
    return rows, summary


def replay(directory=ARCHIVE, stages=study.STAGES):
    m = read_json(directory / "manifests.json")
    check(set(m) == set(stages), "Unexpected archive stages")
    a = defaultdict(list)
    for entry in read_jsonl(directory / "answers.jsonl"):
        stage = entry.pop("stage")
        a[stage].append(entry)
    rows, summary, table = report(m, a, read_json(directory / "padding.json"))
    check(read_json(directory/"summary.json") == summary and (directory/"cases.tsv").read_text() == table,
          "Published results changed")
    return rows, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    view = parser.add_mutually_exclusive_group()
    view.add_argument("--stage", choices=study.STAGES, help="Show prompts, answers and expected fields")
    view.add_argument("--audit", action="store_true", help="Check mutations and revisions without model replies")
    view.add_argument("--traces", action="store_true", help="Show rule application to actual extractions")
    view.add_argument("--relations", action="store_true", help="Check related replies against each other and a starting answer")
    view.add_argument("--resolve", type=Path, help="Check a new JSON display in a supported topic")
    parser.add_argument("--export-dir", type=Path, help="Create a new archive from original run logs")
    args = parser.parse_args()
    if args.audit or args.resolve:
        if args.export_dir:
            parser.error("Export and records-only checks are separate")
        if args.audit:
            result = dict(construction=reasoning_audit.audit(), stations=station_audit(), recurrences=reasoning_audit.report_audit())
        else:
            data = read_json(args.resolve)
            check(isinstance(data, dict) and data.keys() == {"topic", "claim", "records"},
                  "Expected topic, claim and records")
            result = reasoning_audit.resolve(reasoning_audit.vocabulary(data["topic"]),
                                             data["claim"], data["records"])
        print(json.dumps(result, indent=2))
        return
    if args.export_dir:
        export(args.export_dir)
    data, summary = replay(args.export_dir or ARCHIVE)
    if args.relations:
        import review_relations
        result = review_relations.analyze(data)
        path = (args.export_dir or ARCHIVE) / "relations.json"
        if args.export_dir:
            save(path, result)
        check(read_json(path) == result, "Changed relationship checks")
        print(json.dumps({k: {n: v for n,v in row.items() if n != "pairs"}
                          for k, row in result.items()}, indent=2))
    elif args.traces:
        print(json.dumps(traces(data), indent=2))
    elif args.stage:
        print(json.dumps([r for r in data if r["stage"] == args.stage], indent=2))
    else:
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
