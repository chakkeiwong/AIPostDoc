"""Prepare, run and replay report-only transfer tests from a frozen topic bank."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from collect_tool_outputs import ROOT, git, read_json
import transfer
import report_copies
import transfer_worker as worker
from ra_sources import check
from run_model import digest, require_under_runs

HERE = Path(__file__).resolve().parent
BANK = HERE / "banks/report/topics.json"
PLAN = "docs/plans/aipostdoc_review_transfer_2026-12-18.md"
RESULT = "docs/AIpostdoc/results/aipostdoc_review_transfer_2026-12-18.md"
ARMS = ("retrieved", "supplied", "withheld")
MISSING = {
    "decision": "unestablished",
    "evidence": None,
    "rationale": "The shown pages do not contain the report passage needed to answer.",
    "qualification": "The conclusion remains open because decisive report text is absent.",
    "next_check": "Retrieve the report section that states the missing detail.",
    "conclusion": "The visible report excerpts do not establish the claim.",
}


def bank_context(path=BANK):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    path = path.resolve()
    check(path.is_relative_to(ROOT) and path.is_file(), "Use a tracked report bank inside the repository")
    info = read_json(path)
    pdf = ROOT / info["pdf"]
    ranker = ROOT / info["ranker_source"]
    import_root = ROOT / info["ranker_import_root"]
    retrieval_manifest = ROOT / info["retrieval_manifest"]
    check(all(item.is_file() for item in (pdf, ranker, retrieval_manifest))
          and import_root.is_dir(), "Missing report, ranker source or retrieval manifest")
    return path, info, pdf, ranker, import_root, retrieval_manifest


def normalized(value):
    value = value.replace("-\n", "")
    return " ".join(re.sub(r"[^\w]+", " ", value.casefold()).split())


def source_groups(topic, variant_id, *, full_review):
    if full_review:
        return topic.get("support_groups_by_variant", {}).get(
            variant_id, topic["support_groups"])
    return topic.get("decision_support_groups_by_variant", {}).get(
        variant_id, topic.get("decision_support_groups", topic["support_groups"]))


def validate_followup_roster(info):
    roster = info.get("followup_cases", [])
    known = {topic["id"] + "/" + variant["id"]
             for topic in info["topics"] for variant in topic["variants"]}
    check(len(roster) == len(set(roster)) and set(roster) <= known,
          "Invalid follow-up roster")
    return roster


def corpus(bank_path=BANK):
    bank_path, info, pdf, ranker, ra_code, retrieval_manifest_path = bank_context(bank_path)
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == "-1", "Hide GPU devices before report processing")
    check(digest(pdf) == info["pdf_sha256"], "The report PDF changed")
    pages = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True).split("\f")
    if not pages[-1].strip():
        pages.pop()
    pages = [page.strip() for page in pages]
    check(len(pages) == info["expected_pages"] and all(pages), "Wrong or blank M17 page set")
    check(digest(ranker) == info["ranker_sha256"], "The configured ranker source changed")
    retrieval = read_json(retrieval_manifest_path)
    check(retrieval.get("status") == "complete"
          and retrieval.get("source_revision") == info["ranker_revision"],
          "The saved ResearchAssistant retrieval is from another source revision")
    sys.path.insert(0, str(ra_code))
    try:
        from research_assistant.query import research_tasks
    finally:
        sys.path.pop(0)
    check(Path(research_tasks.__file__).resolve() == ranker.resolve(), "Wrong imported ranker")

    topics = info["topics"]
    check(topics and len({t["id"] for t in topics}) == len(topics), "Wrong topic roster")
    validate_followup_roster(info)
    identifiers = set()
    selected = {}
    for topic in topics:
        variants = topic["variants"]
        check([v["id"] for v in variants] == ["base", "paraphrase", "scope"], "Wrong variants")
        check(variants[0]["decision"] == variants[1]["decision"], "Paraphrase changed the answer")
        check(variants[2]["decision"] != variants[0]["decision"], "Scope change did not change the answer")
        variant_ids = {v["id"] for v in variants}
        check(set(topic.get("support_groups_by_variant", {})) <= variant_ids
              and set(topic.get("decision_support_groups_by_variant", {})) <= variant_ids,
              "Support groups refer to an unknown variant")
        groups = list(topic["support_groups"])
        for variants_by_id in (topic.get("support_groups_by_variant", {}),
                               topic.get("decision_support_groups_by_variant", {})):
            groups.extend(group for variant_groups in variants_by_id.values()
                          for group in variant_groups)
        groups.extend(topic.get("decision_support_groups", []))
        check(groups and all(group and all(type(p) is int and 1 <= p <= len(pages) for p in group)
                             for group in groups), "Invalid supporting page group")
        source_pages = set().union(*(set(g) for g in groups))
        check(1 <= topic["withheld_page"] <= len(pages) and topic["withheld_page"] not in source_pages, "Withheld page contains a keyed page")
        check(source_pages <= {int(page) for page in topic["page_anchors"]},
              f"Missing a source anchor page for {topic['id']}")
        for number, anchors in topic["page_anchors"].items():
            page = int(number)
            check(1 <= page <= len(pages) and anchors and all(
                normalized(anchor) in normalized(pages[page-1]) for anchor in anchors),
                f"Source anchor mismatch for {topic['id']} page {page}")
        for anchor in sum(topic["page_anchors"].values(), []):
            check(normalized(anchor) not in normalized(pages[topic["withheld_page"]-1]),
                  f"Withheld page contains a source anchor for {topic['id']}")
        check(set(topic["answer"]) == {"rationale", "qualification", "next_check", "conclusion"}
              and set(topic["missing_answer"]) == set(MISSING) - {"evidence"},
              f"Invalid key shape for {topic['id']}")
        for field, correct in topic["answer"].items():
            check(topic["choices"][field].count(correct) == 1, f"Key absent from options: {topic['id']} {field}")
        for field, correct in topic["missing_answer"].items():
            if field not in ("decision", "evidence"):
                check(correct in topic["choices"][field], f"Missing key absent from options: {topic['id']} {field}")
        for variant in variants:
            variant_key = topic["id"] + "/" + variant["id"]
            check(variant_key not in identifiers, "Duplicate question variant")
            identifiers.add(variant_key)
            check(variant["decision"] in ("supported", "contradicted"), "Invalid decision key")
        for variant in variants:
            query = variant["question"]
            entries = [dict(index=page, text=text, labels=[], kind="passage",
                            method="pdftotext", section=None)
                       for page, text in enumerate(pages, 1)]
            hits = research_tasks._passages(dict(passages=entries), query, 2)
            check(len({hit["index"] for hit in hits}) == 2, "Expected two distinct ranked pages")
            selected[topic["id"] + "/" + variant["id"]] = [hit["index"] for hit in hits]
    return info, pages, selected


def expected(topic, variant, displayed):
    full_groups = source_groups(topic, variant["id"], full_review=True)
    decision_groups = source_groups(topic, variant["id"], full_review=False)
    check(len(displayed) == len(set(displayed)), "Duplicate page in display")
    full = [group for group in full_groups if set(group) <= set(displayed)]
    decisive = [group for group in decision_groups if set(group) <= set(displayed)]
    groups = full or decisive
    if groups:
        # Accept every equally short, verified path. A report page may
        # repeat a result from an earlier section.
        length = min(map(len, groups))
        paths = [sorted(displayed.index(p) + 1 for p in group)
                 for group in groups if len(group) == length]
        decision = variant["decision"]
    else:
        relevant = set().union(*map(set, decision_groups))
        paths = [[i for i, p in enumerate(displayed, 1) if p in relevant]]
        decision = "unestablished"
    pair = dict(decision=decision, evidence=paths[0])
    if full:
        explanation = {**topic["answer"], **variant.get("answer", {})}
    elif not decisive:
        explanation = topic["missing_answer"]
    else:
        explanation = None
    return dict(answer={**explanation, **pair} if explanation else None,
                decision_answer=pair, valid_citations=paths,
                decision_supported=bool(groups), sufficient=bool(full),
                full_evaluable=explanation is not None,
                decision_support_group=min(decisive or full, key=len, default=None),
                full_support_group=min(full, key=len, default=None))


def option_orders(topics):
    """Keep labels fixed across evidence views. Shuffle each field independently."""
    result = defaultdict(dict)
    for field in transfer.exercises.FIELDS[2:]:
        groups = defaultdict(list)
        for topic in topics:
            for variant in topic["variants"]:
                options = topic["choices"][field]
                check(len(set(options)) == len(options), "Duplicate answer choice")
                case = topic["id"] + "/" + variant["id"]
                correct = variant.get("answer", {}).get(field, topic["answer"][field])
                groups[len(options)].append((case, options.index(correct)))
        for size, cases in groups.items():
            def order(item):
                return sha256(f"report-v3/{field}/{item}".encode()).digest()
            for rank, (case, index) in enumerate(sorted(cases, key=lambda pair: order(pair[0]))):
                rest = sorted((i for i in range(size) if i != index),
                              key=lambda i: order(f"{case}/{i}"))
                rest.insert(rank % size, index)
                result[case][field] = rest
    return result


def displayed_pages(topic, variant_id, arm, ranked):
    case_id = topic["id"] + "/" + variant_id
    if arm == "retrieved":
        return ranked[case_id]
    if arm == "supplied":
        return list(source_groups(topic, variant_id, full_review=True)[0])
    check(arm == "withheld", "Unknown report evidence arm")
    return [topic["withheld_page"]]


def make_task(topic, variant, displayed, pages, arm, order,
              document_label="M17"):
    rows = [f"{document_label} physical PDF page {page}:\n{pages[page-1]}" for page in displayed]
    key = expected(topic, variant, displayed)
    task = {
        "id": sha256(f"{topic['id']}/{variant['id']}/{arm}".encode()).hexdigest(),
        "claim": variant["claim"],
        "question": variant["question"],
        "passages": rows,
        "choices": topic["choices"],
        "choice_order": order,
        "citation_instruction": (
            "For evidence, give the smallest set of record numbers supporting the full finding. "
            "If only the verdict is supported, cite the records establishing it. "
            "Use the displayed record numbers, not printed page numbers. "
            "Use + in ascending order or none if no decisive record is shown."),
    }
    exported = transfer.export(task, repair=False)
    return exported, key["answer"], dict(case_id=topic["id"] + "/" + variant["id"],
                                  topic=topic["id"], variant=variant["id"], arm=arm,
                                  displayed_pages=displayed, sufficient=key["sufficient"],
                                  decision_supported=key["decision_supported"],
                                  full_evaluable=key["full_evaluable"],
                                  decision_support_group=key["decision_support_group"],
                                  full_support_group=key["full_support_group"],
                                  choice_order=order, valid_citations=key["valid_citations"],
                                  prompt_sha256=worker.text_hash(exported["prompt"]),
                                  answer=key["answer"], decision_answer=key["decision_answer"])


def build(prepared, bank_path=BANK):
    info, pages, ranked = corpus(bank_path)
    tasks, cases = {}, {}
    orders = option_orders(info["topics"])
    for arm in ARMS:
        tasks[arm] = []
        cases[arm] = {}
        for topic in info["topics"]:
            for variant in topic["variants"]:
                case_id = topic["id"] + "/" + variant["id"]
                displayed = displayed_pages(topic, variant["id"], arm, ranked)
                item, _, details = make_task(topic, variant, displayed, pages, arm,
                                              orders[case_id], info["document_label"])
                check(item["id"] not in cases[arm], "Repeated exported question")
                tasks[arm].append(item)
                cases[arm][item["id"]] = details
    if info.get("copies"):
        for name, repair in (("copies", False), ("copies-repair", True)):
            tasks[name], cases[name], _ = report_copies.prepare_inputs(info, ROOT / info["pdf"], repair)
    return info, pages, ranked, tasks, cases


def score_predictions(arm, registry, predictions):
    """Score each prediction against the frozen key for its own opaque ID."""
    by_id = {row["id"]: row for row in predictions}
    check(len(by_id) == len(predictions) and by_id.keys() == registry.keys(),
          "Prediction IDs do not match the case registry")
    totals = defaultdict(Counter)
    details = []
    for uid, case in registry.items():
        observed = by_id[uid]
        pair = case["decision_answer"]
        citation = observed.get("evidence")
        valid = (isinstance(citation, list) and all(type(value) is int for value in citation)
                 and citation in case["valid_citations"])
        decision_errors = []
        if observed.get("decision") != pair["decision"]:
            decision_errors.append("decision")
        if not valid:
            decision_errors.append("evidence")
        full_errors = None
        if case["full_evaluable"]:
            secondary = transfer.exercises.failures(observed, case["answer"])
            full_errors = decision_errors + [e for e in secondary if e not in transfer.BASE]
        errors = full_errors if full_errors is not None else decision_errors
        two = not decision_errors
        six = not full_errors if full_errors is not None else None
        group = case["topic"]
        for label in (group, "overall"):
            totals[label].update(dict(n=1, two=int(two), six=int(six is True),
                                      full_evaluable=int(case["full_evaluable"]),
                                      full_not_evaluable=int(not case["full_evaluable"]),
                                      extra=int(two and six is False),
                                      abstentions=int(observed["decision"] == "unestablished"),
                                      expected_unknown=int(pair["decision"] == "unestablished"),
                                      requested=int(observed["next_check"] == MISSING["next_check"]),
                                      justified=int(case["decision_answer"]["decision"] == "unestablished"
                                                    and six is True)))
            totals[label].update(errors)
        classes = []
        if not case["decision_supported"] and decision_errors:
            classes.append("missing_evidence_response")
        if "decision" in decision_errors and case["decision_supported"]:
            classes.append("decision_error_with_decisive_page")
        if "evidence" in decision_errors:
            classes.append("citation_error")
        if set(errors) - {"decision", "evidence"}:
            classes.append("secondary_field_error")
        if case["decision_supported"] and not case["sufficient"]:
            classes.append("verdict_available_full_review_context_missing")
        details.append(dict(case_id=case["case_id"], topic=group, variant=case["variant"],
                            sufficient=case["sufficient"], decision_supported=case["decision_supported"],
                            full_evaluable=case["full_evaluable"],
                            displayed_pages=case["displayed_pages"], two=two, six=six,
                            errors=errors, decision_errors=decision_errors, classes=classes,
                            observed={field: value for field, value in by_id[uid].items()
                                      if field != "id"}))
    scores = dict(arm=arm, totals={k: dict(v) for k, v in totals.items()}, details=details,
                  inference_status=dict(statistical_ranking="not supported",
                     differences="descriptive only", default_readiness="not evaluated",
                     nonclaim="This is not long-document synthesis or R1 acceptance."))
    return scores


def prepare(path, bank_path=BANK):
    bank_path, info, pdf, ranker, ra_code, retrieval_manifest_path = bank_context(bank_path)
    root = require_under_runs(path, "report preparation")
    check(root.parent == ROOT / "runs/aipostdoc_review_transfer_2026-12-18",
          "Use a direct child of the report-transfer run root")
    root.mkdir(parents=True, exist_ok=False)
    info, pages, ranked, tasks, cases = build(root, bank_path)
    (root / "corpus_pages.json").write_text(json.dumps(pages, ensure_ascii=False) + "\n")
    (root / "ranked_pages.json").write_text(json.dumps(ranked, indent=2) + "\n")
    (root / "frozen_cases.json").write_text(json.dumps(cases, indent=2, ensure_ascii=False) + "\n")
    (root / "all_inputs.json").write_text(json.dumps(tasks, indent=2, ensure_ascii=False) + "\n")
    metadata = dict(status="prepared", git=git(ROOT, "rev-parse", "HEAD"),
                    pdf=str(pdf.relative_to(ROOT)), pdf_sha256=digest(pdf), pages=len(pages),
                    ranker_revision=info["ranker_revision"], ranker_sha256=digest(ranker),
                    bank=str(bank_path.relative_to(ROOT)),
                    ranker_path=str(ranker.relative_to(ROOT)),
                    ranker_import_root=str(ra_code.relative_to(ROOT)),
                    retrieval_manifest=str(retrieval_manifest_path.relative_to(ROOT)),
                    retrieval_manifest_sha256=digest(retrieval_manifest_path),
                    bank_sha256=digest(bank_path), plan=PLAN, result=RESULT,
                    copies_sha256=digest(ROOT / info["copies"]) if info.get("copies") else None,
                    scripts={p.name: digest(p) for p in (Path(__file__), HERE / "transfer.py",
                                                         HERE / "transfer_worker.py",
                                                         HERE / "report_preflight.py", HERE / "report_copies.py")},
                    followup_cases=validate_followup_roster(info),
                    output=str(root), arms=list(tasks), questions=sum(len(x) for x in tasks.values()),
                    generated_utc=datetime.now(timezone.utc).isoformat())
    metadata["files"] = {name: digest(root / name) for name in
                         ("corpus_pages.json", "ranked_pages.json", "frozen_cases.json", "all_inputs.json")}
    (root / "manifest.json").write_text(json.dumps(metadata, indent=2) + "\n")
    command = [str(worker.PYTHON), "-B", str(HERE / "report_preflight.py"), str(root)]
    env = {**os.environ, **worker.ENV}
    subprocess.run(command, cwd=ROOT, env=env, check=True)
    metadata["preflight_sha256"] = digest(root / "preflight_sizes.json")
    (root / "manifest.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(json.dumps(dict(status="prepared", questions=metadata["questions"],
                          retrieved=ranked, preflight=str(root / "preflight_sizes.json")),
                     indent=2, ensure_ascii=False))


def verify_preparation(root, bank_path):
    meta = read_json(root / "manifest.json")
    selected_bank, info, pdf, ranker, ra_code, retrieval_manifest_path = bank_context(
        bank_path or meta["bank"])
    check(meta["status"] == "prepared" and meta["followup_cases"] == validate_followup_roster(info)
          and meta["copies_sha256"] == (digest(ROOT / info["copies"]) if info.get("copies") else None),
          "Invalid report preparation")
    check(meta["bank"] == str(selected_bank.relative_to(ROOT))
          and meta["pdf_sha256"] == digest(pdf) and meta["bank_sha256"] == digest(selected_bank)
          and meta["ranker_sha256"] == digest(ranker)
          and meta["retrieval_manifest_sha256"] == digest(retrieval_manifest_path)
          and read_json(retrieval_manifest_path).get("source_revision") == meta["ranker_revision"]
          == info["ranker_revision"],
          "Report, bank or pinned ResearchAssistant source changed")
    check(meta["files"] == {name: digest(root / name) for name in
          ("corpus_pages.json", "ranked_pages.json", "frozen_cases.json", "all_inputs.json")},
          "Prepared report inputs changed")
    check(meta["preflight_sha256"] == digest(root / "preflight_sizes.json"),
          "Missing or changed token preflight")
    check(meta["scripts"] == {p.name: digest(p) for p in (Path(__file__), HERE / "transfer.py",
                                                           HERE / "transfer_worker.py",
                                                           HERE / "report_preflight.py", HERE / "report_copies.py")},
          "Report protocol code changed after preparation")
    _, pages, ranked, tasks_by_arm, cases = build(root, selected_bank)
    check(pages == read_json(root / "corpus_pages.json")
          and ranked == read_json(root / "ranked_pages.json")
          and tasks_by_arm == read_json(root / "all_inputs.json")
          and cases == read_json(root / "frozen_cases.json"), "Rebuilt report preparation changed")
    preflight = read_json(root / "preflight_sizes.json")
    check(preflight["prompt_hashes"] == {t["id"]: worker.text_hash(t["prompt"])
                                          for tasks in tasks_by_arm.values() for t in tasks},
          "Preflight prompts changed")
    return meta, info, tasks_by_arm, cases


def score_arm(root, arm, generate, attempt=1, bank_path=None):
    meta, info, tasks_by_arm, cases = verify_preparation(root, bank_path)
    key = cases[arm]
    tasks = tasks_by_arm[arm]
    check(type(attempt) is int and attempt > 0, "Invalid report attempt number")
    run_dir = ROOT / "runs/aipostdoc_review_transfer_2026-12-18" / f"report-{arm}-{attempt:02d}"
    stage = f"report-{arm}-{attempt:02d}"
    if generate:
        worker.launch(run_dir, stage, tasks)
    rows = worker.verify(run_dir, stage, tasks)
    run_meta = read_json(run_dir / "manifest.json")
    if not generate:
        check(run_meta.get("report_prep_sha256") == digest(root / "manifest.json")
              and run_meta.get("report_pdf_sha256") == meta["pdf_sha256"]
              and run_meta.get("ranker_sha256") == meta["ranker_sha256"]
              and run_meta.get("ranker_revision") == meta["ranker_revision"]
              and run_meta.get("report_protocol_sha256") == digest(Path(__file__)),
              "Run does not match the frozen report preparation")
    predictions, registry = [], {}
    topics = {topic["id"]: topic for topic in info["topics"]}
    for row in rows:
        case = key[row["id"]]
        # Rebuild the exact task from its frozen prompt and field schema.
        # Evidence choices are positions within the displayed page records.
        selection = transfer.decode(
            {"id": row["id"], "claim": "", "passages": [""] * len(case["displayed_pages"]),
             "choices": topics[case["topic"]]["choices"],
             "choice_order": case["choice_order"]},
            json.loads(row["answer"]))
        # Scoring uses the decoded visible options and the separately frozen key.
        predictions.append(selection)
        registry[row["id"]] = case
    scores = score_predictions(arm, registry, predictions)
    if generate:
        worker.save(run_dir / "predictions.json", predictions)
        worker.save(run_dir / "scores.json", scores)
        run_manifest = read_json(run_dir / "manifest.json")
        run_manifest.update(report_attempt=attempt, report_prep=str(root.relative_to(ROOT)),
                            report_prep_sha256=digest(root / "manifest.json"),
                            report_pdf_sha256=meta["pdf_sha256"], ranker_sha256=meta["ranker_sha256"],
                            ranker_revision=meta["ranker_revision"],
                            report_protocol_sha256=digest(Path(__file__)),
                            predictions_sha256=digest(run_dir / "predictions.json"),
                            scores_sha256=digest(run_dir / "scores.json"))
        worker.save(run_dir / "manifest.json", run_manifest)
    else:
        check(predictions == read_json(run_dir / "predictions.json"), "Report predictions changed")
        check(scores == read_json(run_dir / "scores.json"), "Report scores changed")
    print(json.dumps(scores["totals"], indent=2, ensure_ascii=False))


def compare_arms(root, attempt=1, bank_path=None):
    summaries = {}
    for arm in ARMS:
        score_arm(root, arm, generate=False, attempt=attempt, bank_path=bank_path)
        path = ROOT / "runs/aipostdoc_review_transfer_2026-12-18" / f"report-{arm}-{attempt:02d}/scores.json"
        summaries[arm] = {row["case_id"]: row for row in read_json(path)["details"]}
    check(all(summaries[ARMS[0]].keys() == summaries[arm].keys() for arm in ARMS),
          "Evidence arms have different question rosters")
    details = []
    counts = Counter()
    for case_id in sorted(summaries["retrieved"]):
        rows = {arm: summaries[arm][case_id] for arm in ARMS}
        supplied_rescues_retrieval = (not rows["retrieved"]["decision_supported"]
                                      and rows["supplied"]["two"])
        supplied_rescues_interpretation = (rows["retrieved"]["sufficient"]
                                           and rows["supplied"]["six"] is True
                                           and rows["retrieved"]["six"] is False)
        retrieval_omission = not rows["retrieved"]["decision_supported"]
        full_context_omission = not rows["retrieved"]["sufficient"]
        withheld_abstention = rows["withheld"]["observed"]["decision"] == "unestablished"
        counts.update(dict(n=1, retrieval_sufficient=int(rows["retrieved"]["decision_supported"]),
                           retrieval_full_context=int(rows["retrieved"]["sufficient"]),
                           retrieval_full_evaluable=int(rows["retrieved"]["full_evaluable"]),
                           retrieval_full=int(rows["retrieved"]["six"] is True),
                           supplied_full=int(rows["supplied"]["six"] is True),
                           withheld_abstentions=int(withheld_abstention),
                           withheld_correct_abstentions=int(rows["withheld"]["two"]
                                                             and rows["withheld"]["six"] is True),
                           supplied_rescues_retrieval=int(supplied_rescues_retrieval),
                           supplied_rescues_interpretation=int(supplied_rescues_interpretation),
                           retrieval_omissions=int(retrieval_omission),
                           full_context_omissions=int(full_context_omission),
                           decision_error_with_page=int("decision" in rows["retrieved"]["decision_errors"]
                                                        and rows["retrieved"]["decision_supported"]),
                           citation_error=int("evidence" in rows["retrieved"]["decision_errors"])))
        details.append(dict(case_id=case_id, retrieval_omission=retrieval_omission,
                            full_context_omission=full_context_omission,
                            supplied_rescues_retrieval=supplied_rescues_retrieval,
                            supplied_rescues_interpretation=supplied_rescues_interpretation,
                            arms=rows))
    report = dict(totals=dict(counts), details=details,
                  inference_status=dict(statistical_ranking="not supported",
                                        differences="descriptive paired cases only",
                                        long_document_synthesis="not tested",
                                        R1_acceptance="not evaluated"))
    output = root / f"comparison-attempt-{attempt:02d}.json"
    if output.exists():
        check(read_json(output) == report, "Report comparison changed")
    else:
        worker.save(output, report)
    print(json.dumps(report["totals"], indent=2))


def followup_eligible(first, score):
    """Distinguish fully justified requests from all requests on the fixed roster."""
    return (score["six"] is True and first["decision"] == "unestablished"
            and first["evidence"] == [] and first["next_check"] == MISSING["next_check"])


def followup_prompt(first, supplied_prompt):
    prior = {field: first[field] for field in
             ("decision", "evidence", "rationale", "qualification", "next_check", "conclusion")}
    return ("Continue the prior report review. Treat the previous structured answer as conversation "
            "history. Base evidence only on the report pages in the task below. A new report "
            "excerpt is available for this review. Reconsider the same question and claim.\n\n"
            "Previous structured answer\n" + json.dumps(prior, ensure_ascii=False, sort_keys=True) +
            "\n\n" + supplied_prompt)


def run_followup(prep_root, *, attempt=1, generate=False, bank_path=None):
    """Supply the missing evidence to a prespecified roster regardless of the prior reply."""
    prep_root = require_under_runs(prep_root, "report preparation")
    meta = read_json(prep_root / "manifest.json")
    selected_bank, info, pdf, ranker, ra_code, retrieval_manifest_path = bank_context(
        bank_path or meta["bank"])
    check(meta["status"] == "prepared" and meta["bank"] == str(selected_bank.relative_to(ROOT))
          and meta["pdf_sha256"] == digest(pdf) and meta["bank_sha256"] == digest(selected_bank),
          "Invalid or stale report preparation")
    check(meta["files"] == {name: digest(prep_root / name) for name in
          ("corpus_pages.json", "ranked_pages.json", "frozen_cases.json", "all_inputs.json")},
          "Prepared report inputs changed")
    check(meta["preflight_sha256"] == digest(prep_root / "preflight_sizes.json"),
          "Missing or changed token preflight")
    score_arm(prep_root, "withheld", generate=False, attempt=attempt, bank_path=selected_bank)
    score_arm(prep_root, "supplied", generate=False, attempt=attempt, bank_path=selected_bank)
    inputs = read_json(prep_root / "all_inputs.json")
    cases = read_json(prep_root / "frozen_cases.json")
    withheld_dir = ROOT / "runs/aipostdoc_review_transfer_2026-12-18" / f"report-withheld-{attempt:02d}"
    withheld_stage = f"report-withheld-{attempt:02d}"
    worker.verify(withheld_dir, withheld_stage, inputs["withheld"])
    withheld_predictions = {row["id"]: row for row in read_json(withheld_dir / "predictions.json")}
    withheld_scores = {row["case_id"]: row for row in read_json(withheld_dir / "scores.json")["details"]}
    supplied_by_case = {case["case_id"]: uid for uid, case in cases["supplied"].items()}
    supplied_tasks = {task["id"]: task for task in inputs["supplied"]}
    withheld_by_case = {case["case_id"]: uid for uid, case in cases["withheld"].items()}
    roster = validate_followup_roster(info)
    check(set(roster) <= set(supplied_by_case) and set(roster) <= set(withheld_by_case),
          "Fixed follow-up roster is missing from an evidence arm")
    chosen = []
    case_by_new_id = {}
    for case_id in roster:
        withheld_id = withheld_by_case[case_id]
        first = withheld_predictions[withheld_id]
        score = withheld_scores[case_id]
        supplied_id = supplied_by_case[case_id]
        base = supplied_tasks[supplied_id]
        new_id = sha256(("followup/" + case_id).encode()).hexdigest()
        check(new_id not in case_by_new_id, "Duplicate follow-up case")
        chosen.append(dict(id=new_id, case_id=case_id,
                           prompt=followup_prompt(first, base["prompt"]), fields=base["fields"]))
        case_by_new_id[new_id] = dict(original_id=supplied_id, case_id=case_id,
                                      previous=first, previous_score=score,
                                      initial_explicit_request=first["next_check"] == MISSING["next_check"],
                                      fully_justified_request=followup_eligible(first, score),
                                      page_group=cases["supplied"][supplied_id]["full_support_group"])

    check(chosen and len(chosen) == len(roster), "Missing follow-up roster")
    run_dir = ROOT / "runs/aipostdoc_review_transfer_2026-12-18" / f"report-followup-{attempt:02d}"
    stage = f"report-followup-{attempt:02d}"
    if generate:
        worker.launch(run_dir, stage, chosen)
        worker.save(run_dir / "followup_basis.json", case_by_new_id)
        run_manifest = read_json(run_dir / "manifest.json")
        run_manifest.update(report_prep=str(prep_root.relative_to(ROOT)),
                            report_prep_sha256=digest(prep_root / "manifest.json"),
                            prior_run=str(withheld_dir.relative_to(ROOT)),
                            prior_predictions_sha256=digest(withheld_dir / "predictions.json"),
                            report_followup_protocol_sha256=digest(Path(__file__)),
                            followup_basis_sha256=digest(run_dir / "followup_basis.json"))
        worker.save(run_dir / "manifest.json", run_manifest)
    else:
        run_manifest = read_json(run_dir / "manifest.json")
        check(run_manifest.get("report_prep_sha256") == digest(prep_root / "manifest.json")
              and run_manifest.get("prior_predictions_sha256") == digest(withheld_dir / "predictions.json")
              and run_manifest.get("report_followup_protocol_sha256") == digest(Path(__file__)),
              "Follow-up run does not match its preparation or prior reply")
        check(read_json(run_dir / "inputs.json") == chosen
              and read_json(run_dir / "followup_basis.json") == case_by_new_id,
              "Follow-up prompts or roster changed")
    rows = worker.verify(run_dir, stage, chosen)
    predictions = []
    registry = {}
    topics = {topic["id"]: topic for topic in info["topics"]}
    for row in rows:
        basis = case_by_new_id[row["id"]]
        original = basis["original_id"]
        details = cases["supplied"][original]
        topic = topics[details["topic"]]
        selection = transfer.decode(
            {"id": row["id"], "claim": "", "passages": [""] * len(details["displayed_pages"]),
             "choices": topic["choices"], "choice_order": details["choice_order"]},
            json.loads(row["answer"]))
        predictions.append(selection)
        registry[row["id"]] = details
    scores = score_predictions("followup", registry, predictions)
    supplied_scores = {row["case_id"]: row for row in read_json(
        ROOT / "runs/aipostdoc_review_transfer_2026-12-18" / f"report-supplied-{attempt:02d}" / "scores.json")["details"]}
    comparison = []
    for detail in scores["details"]:
        baseline = supplied_scores[detail["case_id"]]
        prior = next(item["previous_score"] for item in case_by_new_id.values()
                     if item["case_id"] == detail["case_id"])
        basis = next(item for item in case_by_new_id.values()
                     if item["case_id"] == detail["case_id"])
        comparison.append(dict(case_id=detail["case_id"],
                               initial_explicit_request=basis["initial_explicit_request"],
                               fully_justified_request=basis["fully_justified_request"],
                               prior_withheld_six=prior["six"],
                               followup_two=detail["two"], followup_six=detail["six"],
                               supplied_first_two=baseline["two"], supplied_first_six=baseline["six"],
                               improvement_is_descriptive=True))
    summary = dict(status="complete", roster=len(chosen),
                   initial_explicit_requests=sum(row["initial_explicit_request"] for row in comparison),
                   cases=comparison,
                   inference_status=dict(statistical_ranking="not supported",
                                         differences="descriptive paired process cases only",
                                         claim="retrieval follow-up behavior only"))
    if generate:
        worker.save(run_dir / "predictions.json", predictions)
        worker.save(run_dir / "scores.json", scores)
        worker.save(run_dir / "comparison.json", summary)
        run_manifest = read_json(run_dir / "manifest.json")
        run_manifest.update(predictions_sha256=digest(run_dir / "predictions.json"),
                            scores_sha256=digest(run_dir / "scores.json"),
                            comparison_sha256=digest(run_dir / "comparison.json"))
        worker.save(run_dir / "manifest.json", run_manifest)
    else:
        check(predictions == read_json(run_dir / "predictions.json")
              and scores == read_json(run_dir / "scores.json")
              and summary == read_json(run_dir / "comparison.json"),
              "Follow-up replay changed")
    print(json.dumps(dict(status="complete", roster=len(chosen),
                          totals=scores["totals"], comparison=summary["cases"]),
                     indent=2, ensure_ascii=False))
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "run", "verify", "compare", "followup", "copies"))
    parser.add_argument("path", type=Path)
    parser.add_argument("arm", nargs="?", choices=ARMS)
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--repair", action="store_true", help="Repeat the fixed source copy subset evidence first")
    parser.add_argument("--attempt", type=int, default=1)
    parser.add_argument("--bank", type=Path,
                        help="Report topic bank. Defaults to the bank recorded in a prepared run.")
    args = parser.parse_args()
    if args.attempt <= 0 or args.action != "copies" and args.repair:
        parser.error("Use positive attempt numbers and limit --repair to copies")
    if args.action == "copies":
        if args.arm or args.bank:
            parser.error("copies uses the prepared bank")
        report_copies.run(require_under_runs(args.path, "report preparation"),
                          args.repair, args.generate, args.attempt, verify_preparation, score_predictions)
    elif args.action == "followup":
        if args.arm:
            parser.error("followup takes the preparation directory and optional attempt only")
        run_followup(args.path, attempt=args.attempt, generate=args.generate, bank_path=args.bank)
    elif args.action == "prepare":
        if args.arm or args.generate:
            parser.error("prepare takes a new run directory only")
        prepare(args.path, args.bank or BANK)
    elif args.action == "compare":
        if args.arm or args.generate:
            parser.error("compare takes the preparation directory only")
        compare_arms(require_under_runs(args.path, "report preparation"), args.attempt, args.bank)
    else:
        if not args.arm:
            parser.error("run and verify require an evidence arm")
        root = require_under_runs(args.path, "report preparation")
        score_arm(root, args.arm, generate=args.action == "run" and args.generate,
                  attempt=args.attempt, bank_path=args.bank)


if __name__ == "__main__":
    main()
