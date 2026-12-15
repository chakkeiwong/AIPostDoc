"""Exercise deterministic helpers from pinned upstream source."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys
import time

from master import stage
from restart import examples


def load(name, work):
    source = stage(name, work, time.time() + 45)
    spec = spec_from_file_location(name, work / source["file"])
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module, source


def checks(work, output_dir):
    coverage, coverage_source = load("orchestra", work)
    correct, incorrect = examples()[0]["revision"].split(". ", 1)
    supported = {"text": correct, "status": "supported"}
    unmapped = {"text": incorrect, "status": "unmapped"}
    drclaw, citation_source = load("drclaw", work)
    tex_file = output_dir / "citation.tex"
    with tex_file.open("x") as stream:
        stream.write(r"See \cite{kwa2025}.")
    title = "Measuring AI Ability to Complete Long Software Tasks"
    citations = {}
    for case, key, link in (("correct", "kwa2025", "2503.14499"),
                            ("wrong_link", "kwa2025", "2602.07267"),
                            ("wrong_key", "liu2026", "2503.14499")):
        bib_file = output_dir / (case + ".bib")
        with bib_file.open("x") as stream:
            stream.write(f"@article{{{key}, title={{{title}}}, url={{https://arxiv.org/abs/{link}}}}}\n")
        entries = drclaw.load_bibtex(str(bib_file))
        citations[case] = drclaw.check_citation_consistency(drclaw.extract_latex_citations(str(tex_file)),
                                                           [entry["ID"] for entry in entries])
    audit, audit_source = load("closure", work)
    folder = output_dir / "public"
    folder.mkdir()
    (folder / "questions.json").write_bytes((work / "inputs/questions.json").read_bytes())
    audit.audit_task_inputs(folder)
    records = audit.file_records(folder)
    (folder / "control.txt").write_text("Answer key. Deliberate marker, no answers.")
    try:
        audit.audit_task_inputs(folder)
    except ValueError as exc:
        if "protected-material marker" not in str(exc):
            raise
    else:
        raise ValueError("PhysClosureBench missed the marked control")
    votes, votes_source = load("ambifc", work)
    labels = ["true", "false", "unknown"]
    reference = votes.to_label_distribution(["true"], labels)
    flipped = votes.to_label_distribution(["false"], labels)
    return {
        "closure": {"source": audit_source, "question_records": records, "marked_control_rejected": True},
        "ambifc": {"source": votes_source, "synthetic_labels": labels,
                   "reference": reference.tolist(), "comparison": flipped.tolist(),
                   "entropy_error": float(votes.get_instance_entropy_calibration_error(reference, flipped)),
                   "distribution_error": float(votes.get_distillation_calibration_error(reference, flipped))},
        "paperorchestra": {"source": coverage_source,
            "with_known_error": coverage.coverage({"claims": [supported, unmapped]}),
            "extraction_omits_error": coverage.coverage({"claims": [supported]}),
            "no_extracted_claims": coverage.coverage({"claims": []})},
        "drclaw": {"source": citation_source, "tex_bib_key_check": citations,
            "correct_title_pair": drclaw.match_title(title, title),
            "wrong_title_pair": drclaw.match_title(title, "BRIDGE")},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    fixtures = args.output.parent / "source-fixtures"
    fixtures.mkdir()
    result = checks(args.work, fixtures)
    with args.output.open("x") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
