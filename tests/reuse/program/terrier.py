"""Run PyTerrier on a separate seven-question corpus per variant."""
import json
import os
from pathlib import Path
import re
import sys
import tempfile


def search(work):
    os.environ.update(PYTERRIER_HOME=str(work / "jars"), TERRIER_VERSION="5.11",
                      TERRIER_HELPER_VERSION="0.0.8")
    import pyterrier as pt
    pt.java.mavenresolver.offline()
    pt.java.set_memory_limit(768)
    cases = json.loads((work / "inputs/records.json").read_text())
    results = {}
    for reverse in (False, True):
        ids = (4, 3, 2, 1) if reverse else (1, 2, 3, 4)
        picks = results["terrier_reverse" if reverse else "terrier"] = {}
        for side in ("_a", "_b"):
            # Exclude the counterfactual. Retain the same four candidates for each ranking.
            subset = [c for c in cases if c["id"].endswith(side)]
            docs = [{"docno": f"{n}-{i}", "text": c["passages"][i-1]}
                    for n, c in enumerate(subset) for i in ids]
            with tempfile.TemporaryDirectory(dir=work) as tmp:
                index = pt.terrier.IterDictIndexer(tmp).index(docs)
                engine = pt.terrier.Retriever(index, wmodel="BM25", num_results=len(docs))
                for n, c in enumerate(subset):
                    query = " ".join(re.findall(r"\w+", c["question"].lower()))
                    ranking = engine.search(query)
                    hits = [int(x.split("-")[1]) for x in ranking.docno if x.startswith(f"{n}-")]
                    picks[c["id"]] = hits[:2]
    return results


if __name__ == "__main__":
    Path(sys.argv[2]).write_text(json.dumps(search(Path(sys.argv[1])), indent=2) + "\n")
