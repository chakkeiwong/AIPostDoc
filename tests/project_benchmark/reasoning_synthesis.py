"""Two paper descriptions and a separate counterfactual report. Keep the two sources distinct."""

from itertools import product
from pathlib import Path

from collect_tool_outputs import read_json
from ra_chain import text_hash
from ra_sources import check, normalize, pages
from reasoning_cases import BANK, reference, review, review_task
from run_model import digest


def verify_papers(libraries):
    """Check local ResearchAssistant copies. Source text stays in the local library."""
    records = {}
    for name, data in read_json(BANK/"papers.json")["sources"].items():
        manifest = read_json(BANK.parent / data["bank"] / "source_manifest.json")
        source, = (s for s in manifest["sources"] if s["source_id"] == data["id"])
        pdf = Path(libraries[name]) / source["path"]
        check(digest(pdf) == source["sha256"], "Wrong source edition")
        raw = pages(pdf, raw=True)
        for index, anchors in data["anchors"].items():
            page = normalize(raw[int(index)-1])
            for phrase in anchors:
                check(normalize(phrase) in page, f"{name} p. {index}: {phrase}")
        records[name] = dict(source=data["id"], edition=source["sha256"], commit=manifest["commit"],
                             checked_pages=sorted(map(int, data["anchors"])))
    return records


def paper_cases():
    topic = read_json(BANK / "papers.json")
    for paraphrase, rev, neg in product(range(2), repeat=3):
        order = {name: 2*paraphrase+rev+i for i, name in enumerate(
            ("rationale", "qualification", "next_check", "conclusion"))}
        for state, visible in (("target", ("ar", "state")), ("no_ar", ("state",)),
                               ("no_state", ("ar",)), ("neither", ())):
            passages = []
            evidence = []
            for i, key in enumerate(("ar", "state")):
                passages.append(topic["other"][i])
                if key in visible:
                    passage = topic["sources"][key]["passages"][paraphrase]
                    position = len(passages)+1
                    evidence.append(5-position if rev else position)
                else:
                    passage = topic["replacements"][key][paraphrase]
                passages.append(passage)
            if rev:
                passages.reverse()
            task = review_task(topic, passages, neg, order)
            # The first proposition states a difference. The other three
            # designs leave at least one of the necessary descriptions out.
            key = reference(topic, state, evidence, neg)
            yield dict(topic="papers", state=state, phrasing=paraphrase, reverse=rev,
                       negative=neg, task=task, expected=key)


def paper_reviews(repair):
    schedule = []
    for case in paper_cases():
        if repair:
            prompt = review(case, "Compare the two procedures separately. Look for the inputs "
                            "to the network and for the contribution to the objective. "
                            "Do you have both missing-target descriptions?")
            fields = ("rationale", "evidence", "qualification", "decision", "next_check", "conclusion")
            prompt["prompt"] = prompt["prompt"].rsplit("in this order: ", 1)[0] + (
                "in this order: " + ", ".join(fields) + ".")
            prompt["fields"] = {k: prompt["fields"][k] for k in fields}
            prompt["id"] = text_hash(prompt["prompt"])
        else:
            prompt = review(case)
        schedule.append((prompt, case, "focused" if repair else "A"))
    return schedule


def report_cases():
    """Change the recurrence for Cedar while keeping the Pine rule and estimation facts fixed."""
    bank = read_json(BANK / "forecast_report.json")
    for rev in (0, 1):
        for variant in ("original", "paraphrase", "changed", "omitted"):
            content = bank["sections"][variant]
            records = [bank["introduction"], content, bank["pine"],
                       bank["implementation"] if variant != "omitted" else bank["other"],
                       bank["limitations"]]
            if rev:
                records.reverse()
            prompt = "\n\n".join([bank["question"], *records, *[
                k + "? " + " / ".join(choices) for k, choices in bank["fields"].items()],
                "Return one JSON object in this order: " + ", ".join(bank["fields"]) + "."])
            uid = text_hash(prompt)
            fields = bank["fields"]
            item = dict(id=uid, prompt=prompt, fields=fields)
            expected = dict(zip(fields, bank["key"][variant], strict=True))
            case = dict(task=dict(id=uid), state=variant, topic="report", reverse=rev, expected=expected)
            yield item, case, "propagation"
