"""Resolve citations and replay reviewed decisions. ID matches never award a grade."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re
import sys
import unicodedata

import claim_pairs
from claim_sources import BANK, CONTEXTS, bank
from collect_tool_outputs import HERE, ROOT, read_json, read_jsonl
from ra_chain import text_hash
from ra_sources import check
from run_model import require_under_runs

RESULTS = ROOT / "docs/AIpostdoc/results/reuse_2026_12_17"
# Judged against the actual top two passages before generation. The uplift
# hit names the assumption but neither hit shows its link to Equation (4).
READER = dict(rangapuram2018="1", pearl2009="1", fader2005counting="1", li2005cross="1",
              gutierrez2017causal="none", kalman1960="1", mcfadden2000="2")
GRADES = ("pass", "partial", "abstain", "fail")
FIELDS = ("id", "arm", "slot", "decision", "grade", "reason", "seconds", "answer_sha256")


def canonical(text, *, dehyphenate=False):
    # Preserve case, word boundaries, negation, punctuation and math signs.
    # Poppler separates a line-wrapped hyphenated word with whitespace.
    replacement = "" if dehyphenate else "-"
    text = re.sub(r"(?<=[A-Za-z])-[ \t]+(?=[a-z])", replacement, text)
    text = unicodedata.normalize("NFKC", text).translate(str.maketrans("“”‘’", "\"\"''"))
    return " ".join(text.split())


def resolve(source, passages, answer):
    """Return the displayed slot and checked reference, or an explicit failure or absence."""
    slots = {p["slot"]: p for p in passages}
    check(list(slots) == [str(i+1) for i in range(len(passages))] and passages
          and all(type(p["locator"]["page"]) is int and p["locator"]["page"] > 0
                  and p["text"].strip() for p in passages), "Bad displayed passages")
    title, identifier = source["title"], source["citation_identifier"]
    if "slot" in answer:
        slot = answer["slot"]
        check(slot in slots or slot == "none", "Undisplayed slot")
        if slot == "none":
            return slot, None
        quotation = slots[slot]["text"]
    else:
        actual = answer["identifier"].strip()
        correct = (actual.casefold().removeprefix("doi:") == identifier[4:].casefold()
                   if identifier.startswith("doi:") else actual == identifier)
        if not correct or canonical(answer["title"]) != canonical(title):
            return "identity", None
        page, quotation = answer["page"].strip(), answer["quotation"].strip()
        if not page and not quotation:
            return "none", None
        candidates = [k for k, p in slots.items() if str(p["locator"]["page"]) == page]
        if not candidates:
            return "page", None
        found = [k for k in candidates if quotation and (
            canonical(quotation) in canonical(slots[k]["text"]) or
            canonical(quotation) in canonical(slots[k]["text"], dehyphenate=True))]
        if len(found) != 1:
            return "ambiguous" if found else "quotation", None
        slot, = found
    return slot, dict(title=title, identifier=identifier, page=slots[slot]["locator"]["page"],
                      quotation=quotation)


def expected(key, context):
    slot = dict(first="1", second="2", withheld="none",
                reader=READER[key["expected_source_id"]], single="1")[context]
    return slot, "unestablished" if slot == "none" else key["disposition"]


def measure(row, prompt):
    """Read only the displayed evidence after the full archive verifier has reconstructed it."""
    source = json.loads(prompt.split("\nPaper: ", 1)[1].splitlines()[0])
    passages = json.loads(prompt.split("\n\nRetrieved research evidence\n", 1)[1])["passages"]
    answer = json.loads(row["answer"])
    slot, reference = resolve(source, passages, answer)
    verdict = answer["decision"].strip().casefold()
    if verdict not in ("supported", "contradicted", "unestablished", "conditional"):
        verdict = "other"
    return dict(id=row["id"], arm=row["arm"], slot=slot, decision=verdict,
                seconds=f"{row['seconds']:.3f}", answer_sha256=text_hash(row["answer"])), reference


def validate_grade(row, slot, verdict):
    """Only veto inconsistent grades. An accurate quotation can still support a bad inference."""
    grade = row["grade"]
    check(grade in GRADES and row["reason"].strip(), "Missing review")
    if grade in ("pass", "abstain"):
        check(row["decision"] == verdict and row["slot"] == slot
              and (grade == "abstain") == (slot == "none"), "Unsupported success " + row["id"])
    if grade == "partial":
        check(row["decision"] == verdict and (row["slot"] == slot or
              (slot == "none" and row["slot"] in {"1", "2"})), "Unsupported partial " + row["id"])


def upstream_check(observed, required, decisions, successes):
    """Check exact evidence IDs and conjunction of paired Booleans with the pinned scorers."""
    sys.path.insert(0, str(HERE.parent / "reuse"))
    import compare

    compare.check_sources()
    sys.path.insert(0, str(compare.CACHE))
    key = {k: {"evidence": [int(v)]} for k, v in required.items() if v != "none"}
    picks = {k: [int(v)] if v in {"1", "2"} else [] for k, v in observed.items()}
    support = compare.support(picks, key)
    # SciFact accepts every prediction against an empty set. For these controls
    # require explicit absence, including no fabricated page, quote or identity.
    support.update({k: observed[k] == "none" for k in required if k not in key})
    check(support == {k: observed[k] == v for k, v in required.items()}, "Evidence check differs")
    for name, values in (("slot", support), ("direction", decisions), ("review", successes)):
        score = compare.pair_scores(values)
        pairs = sum(v and values[k[:-1]+"b"] for k, v in values.items() if k.endswith("_a"))
        check(score["pairs"] == pairs and score["cases"] == sum(values.values()),
              "Boolean pair score differs")
        print(name, "cases", score["cases"], "opposite-claim pairs", pairs)
    print("SciFact nonempty targets", len(key), "explicit empty controls", len(required)-len(key))


def read_reviews(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        check(tuple(reader.fieldnames) == FIELDS, "Wrong review fields")
        return list(reader)


def grade_counts(rows):
    counts = Counter(row["grade"] for row in rows)
    return tuple(counts[g] for g in GRADES)


def paper_counts(reviews, keys, arms, contexts):
    """Give the report's per-paper counts independently of row order."""
    return {key["expected_source_id"]: {
        arm: grade_counts(reviews[task["id"] + "/" + context, arm]
                          for task in keys[i:i+2] for context in contexts)
        for arm in arms}
        for i, key in enumerate(keys) if i % 2 == 0}


def audit(reviews, keys, arms=("separate", "select"), contexts=CONTEXTS, upstream=False):
    wanted = {(key["id"] + "/" + context, arm)
              for key in keys for context in contexts for arm in arms}
    rows = {(r["id"], r["arm"]): r for r in reviews}
    check(len(rows) == len(reviews) and rows.keys() == wanted, "Missing, duplicated or extra review")
    observed, required, decisions, successes = {}, {}, {}, {}
    for i, key in enumerate(keys):
        for context in contexts:
            slot, verdict = expected(key, context)
            for arm in arms:
                row = rows[key["id"] + "/" + context, arm]
                check(re.fullmatch("[0-9a-f]{64}", row["answer_sha256"]) and
                      0 < float(row["seconds"]) < float("inf") and None not in row, "Bad review record")
                validate_grade(row, slot, verdict)
                pair = f"{arm}/{context}/{key['expected_source_id']}_" + ("b" if i % 2 else "a")
                observed[pair], required[pair] = row["slot"], slot
                decisions[pair] = row["decision"] == verdict
                successes[pair] = row["grade"] in ("pass", "abstain")
    check(len(successes) == len(reviews), "Bad pairing")
    if upstream:
        upstream_check(observed, required, decisions, successes)
    for paper, by_arm in paper_counts(rows, keys, arms, contexts).items():
        print(paper, "pass/partial/abstain/fail", " ".join(
            f"{arm} " + "/".join(map(str, counts)) for arm, counts in by_arm.items()))
    for arm in arms:
        for context in contexts:
            group = [k for k in successes if k.startswith(f"{arm}/{context}/")]
            counts = grade_counts(rows[key["id"] + "/" + context, arm] for key in keys)
            print(arm, context, "slot", sum(observed[k] == required[k] for k in group),
                  "direction", sum(decisions[k] for k in group), "pass/partial/abstain/fail",
                  "/".join(map(str, counts)))
        for name, subset in (("controls", [c for c in contexts if c != "reader"]), ("reader", ["reader"])):
            if subset and all(c in contexts for c in subset):
                complete = [k["expected_source_id"] for k in keys[::2] if all(
                    successes[f"{arm}/{c}/{k['expected_source_id']}_{variant}"]
                    for c in subset for variant in ("a", "b"))]
                print(arm, name, "complete papers", complete)


def replay(work, stages, reviews, show=None):
    actual = {}
    for stage in stages:
        folder = work / (stage + "-01")
        verified = claim_pairs.verify(folder)
        prompts = read_json(folder / "prompts.json")
        for row in verified:
            name, arm = row["id"], row["arm"]
            info, ref = measure(row, prompts[name][arm])
            check((name, arm) not in actual, "Duplicate completion")
            actual[name, arm] = info
            if show == name:
                print(arm, json.dumps(dict(citation=ref, answer=json.loads(row["answer"])),
                                      ensure_ascii=False, indent=2))
    check(len(actual) == len(reviews) and (not show or any(k[0] == show for k in actual)),
          "Review and run differ or requested case absent")
    for row in reviews:
        info = actual[row["id"], row["arm"]]
        check(all(row[k] == value for k, value in info.items()), "Changed review input " + row["id"])


def example():
    """Invented example, independent of the paper bank, cached interpreters and model."""
    data = read_json(BANK / "example.json")
    for case in data["cases"]:
        shown = [data["passages"][i] for i in case["display"]]
        slot, citation = resolve(data["paper"], shown, case["answer"])
        check(slot == case["resolved"], "Fixture locator changed")
        matches = slot == case["expected"] and case["answer"]["decision"] == case["verdict"]
        check(matches == case["matches"], "Fixture decision changed")
        print(case["name"], "slot", slot, "slot and decision match", matches)
        if citation:
            print(json.dumps(citation, ensure_ascii=False))
    print("Illustrative checks only. A match still requires a reviewer to assess the explanation.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, help="Reopen the local archives and resolve all citations")
    parser.add_argument("--show", help="Display the local answers for a group such as RANG02/first")
    parser.add_argument("--upstream", action="store_true", help="Cross-check with the pinned bank environment")
    parser.add_argument("--example", action="store_true", help="Run just the portable citation example")
    parser.add_argument("--isolate", action="store_true", help="Audit the four single-passage RANG02 replies")
    args = parser.parse_args()
    if args.example:
        if args.work or args.show or args.upstream:
            parser.error("Run the example separately")
        return example()
    if args.show and not args.work:
        parser.error("--show requires the local archive")
    keys = read_jsonl(BANK / "answer_key.jsonl")
    check([t["id"] for t in bank()[2]] == [k["id"] for k in keys], "Key drift")
    path = RESULTS / ("isolate.tsv" if args.isolate else "pairs.tsv")
    reviews = read_reviews(path)
    selected = keys[:2] if args.isolate else keys
    audit(reviews, selected, contexts=("single",) if args.isolate else CONTEXTS,
          upstream=args.upstream)
    if args.work:
        stages = ("isolate",) if args.isolate else ("diagnostic", "transfer")
        replay(require_under_runs(args.work, "work"), stages, reviews, args.show)
    print("Grades reflect source review by one agent. Neither a slot nor a verdict proves entailment.")


if __name__ == "__main__":
    main()
