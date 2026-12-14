from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
MODEL = CORPUS / "08_foundation_model"
CODE = CORPUS / "03_code_and_replication_sources"
OUT = Path(__file__).resolve().parent


TARGETS = {
    "Appendix I": {
        "official_objects": "Tables I.2-I.3; Figures I.9-I.10",
        "same_object_need": "endogenous-QE model variant plus same-variant posterior/draw/output route",
        "positive_terms": ["appendix i", "i.2", "i.3", "i.9", "i.10", "endogenous qe", "phi_qeb", "phi_qek"],
        "fatal_if_only": ["bgs_final0", "bgs_rnk_exo.yaml"],
    },
    "Appendix J": {
        "official_objects": "Tables J.4-J.5; Figures J.11-J.12",
        "same_object_need": "pre-crisis sample, no balance-sheet observables/shocks, posterior/draw/output route",
        "positive_terms": ["appendix j", "j.4", "j.5", "j.11", "j.12", "pre-crisis", "2008q2", "2008q3"],
        "fatal_if_only": ["bgs_final0", "bgs_rnk_exo.yaml"],
    },
    "Appendix K": {
        "official_objects": "Tables K.6-K.7; Figures K.13-K.15",
        "same_object_need": "extended-sample 1983Q1-2019Q4 benchmark posterior/draw/output route",
        "positive_terms": ["appendix k", "k.6", "k.7", "k.13", "k.14", "k.15", "2019q4", "extended sample"],
        "fatal_if_only": ["bgs_final0", "bgs_rnk_exo.yaml"],
    },
    "Appendix L": {
        "official_objects": "Table L.8; Figures L.16-L.17",
        "same_object_need": "borrowing-household model plus same-model posterior/draw/output route",
        "positive_terms": ["appendix l", "l.8", "l.16", "l.17", "borrow", "lending household", "impatient"],
        "fatal_if_only": ["bgs_final0", "bgs_rnk_exo.yaml"],
    },
}


def read_text(path: Path) -> str:
    try:
        return path.read_text(errors="ignore")
    except UnicodeDecodeError:
        return ""


def text_hits(text: str, terms: list[str]) -> list[str]:
    low = text.lower()
    return [term for term in terms if term.lower() in low]


def inspect_npz(path: Path) -> dict:
    z = np.load(path, allow_pickle=True)
    keys = list(z.files)
    shapes = {}
    for key in keys:
        arr = z[key]
        shapes[key] = {"shape": list(getattr(arr, "shape", ())), "dtype": str(getattr(arr, "dtype", ""))}
    all_key_text = " ".join(keys).lower()
    return {
        "path": str(path),
        "kind": "npz",
        "keys": keys,
        "key_text": all_key_text,
        "shapes": shapes,
    }


def inspect_h5(path: Path) -> dict:
    entries: list[dict] = []
    with h5py.File(path, "r") as h5:
        def visit(name, obj):
            entries.append(
                {
                    "name": name,
                    "class": obj.__class__.__name__,
                    "shape": list(getattr(obj, "shape", ())),
                    "dtype": str(getattr(obj, "dtype", "")),
                }
            )

        h5.visititems(visit)
    all_key_text = " ".join(entry["name"] for entry in entries).lower()
    return {
        "path": str(path),
        "kind": "h5",
        "keys": [entry["name"] for entry in entries],
        "key_text": all_key_text,
        "entries": entries,
    }


def main() -> None:
    output_objects = []
    for pattern in ("bgs_final0_*.npz", "bgs_final0_*.h5"):
        for path in sorted(MODEL.rglob(pattern)):
            if path.suffix == ".npz":
                output_objects.append(inspect_npz(path))
            elif path.suffix == ".h5":
                output_objects.append(inspect_h5(path))

    source_files = []
    for path in sorted(CODE.glob("projectlib_*_raw.py")) + sorted(CODE.glob("*.yaml")):
        text = read_text(path)
        source_files.append(
            {
                "path": str(path),
                "kind": path.suffix.lstrip("."),
                "hits": sorted(
                    set(
                        re.findall(
                            r"(bgs_final0|bgs_rnk_exo\.yaml|1998Q1|1973Q1|2019Q4|2008Q2|2008Q3|endogenous|borrow|pre-crisis|mcmc_summary|irfs|counterfactual|shock)",
                            text,
                            flags=re.IGNORECASE,
                        )
                    )
                ),
                "appendix_hits": text_hits(
                    text,
                    [
                        "Appendix I",
                        "Appendix J",
                        "Appendix K",
                        "Appendix L",
                        "I.2",
                        "J.4",
                        "K.6",
                        "L.8",
                        "endogenous QE",
                        "pre-crisis",
                        "borrowing household",
                    ],
                ),
            }
        )

    rows = []
    for lane, target in TARGETS.items():
        object_hits = []
        for obj in output_objects:
            hits = text_hits(obj["key_text"] + " " + obj["path"], target["positive_terms"])
            if hits:
                object_hits.append({"path": obj["path"], "kind": obj["kind"], "hits": hits})

        source_hits = []
        for src in source_files:
            text_blob = " ".join(src["hits"] + src["appendix_hits"]) + " " + src["path"]
            hits = text_hits(text_blob, target["positive_terms"])
            if hits or src["appendix_hits"]:
                source_hits.append({"path": src["path"], "hits": sorted(set(hits + src["appendix_hits"]))})

        status = "same_object_route_not_found"
        reason = "No captured bgs_final0 output key/name or public source script/YAML route names the appendix-specific target."
        if object_hits:
            status = "candidate_route_needs_manual_review"
            reason = "A captured output object has appendix-specific hits; inspect before classifying."
        rows.append(
            {
                "lane": lane,
                "official_objects": target["official_objects"],
                "same_object_need": target["same_object_need"],
                "route_status": status,
                "output_object_hits": json.dumps(object_hits, sort_keys=True),
                "source_script_hits": json.dumps(source_hits, sort_keys=True),
                "reason": reason,
                "nonclaim": "This does not prove private author artifacts do not exist and does not validate or invalidate the published appendix result.",
            }
        )

    inv_path = OUT / "d440_appendix_i_l_output_route_inventory.tsv"
    with inv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    keys_path = OUT / "d440_captured_output_key_inventory.json"
    keys_path.write_text(json.dumps({"outputs": output_objects, "source_files": source_files}, indent=2, sort_keys=True))

    print(json.dumps({"inventory": str(inv_path), "keys": str(keys_path), "rows": rows}, indent=2))


if __name__ == "__main__":
    main()
