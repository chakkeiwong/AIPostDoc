"""One round of title prioritisation, with previously assigned screening labels."""
import json
from pathlib import Path
import re
import sys

from master import SURVEY


def titles():
    candidates = {}
    for path in (SURVEY / "search").glob("*.json"):
        for row in json.loads(path.read_text())["public_candidates"]:
            candidates[row["url"].split("/")[-1]] = row["title"]
    labels = {}
    for line in (SURVEY / "extension/screening.md").read_text().splitlines():
        if not line.startswith("| ["):
            continue
        identifier = re.search(r"openalex.org/(W\d+)\)", line)[1]
        disposition = line.split("|")[-2].strip()
        if disposition.startswith(("Queue ", "[Prior reading]", "[Additional reading]")):
            label = 1
        elif disposition.startswith(("Defer ", "Outside ")):
            label = 0
        else:
            raise ValueError(disposition)
        if identifier in labels or not candidates[identifier].strip():
            raise ValueError(identifier)
        labels[identifier] = label
    if set(labels) != set(candidates) or len(labels) != 76 or sum(labels.values()) != 38:
        raise ValueError("Screening universe has changed")
    return [(i, candidates[i], label) for i, label in labels.items()]


def rank():
    import numpy as np
    import pandas as pd
    from asreview.learner import ActiveLearningCycle
    from asreview.models.classifiers import SVM
    from asreview.models.feature_extractors import Tfidf
    from asreview.models.queriers import Max

    rows = titles()
    labels = np.array([r[2] for r in rows])
    records = pd.DataFrame({"title": [r[1] for r in rows]})
    results = []
    for seed in range(20261215, 20261220):
        rng = np.random.default_rng(seed)
        seen = np.concatenate([rng.choice(np.flatnonzero(labels == y), 2, replace=False)
                               for y in (0, 1)])
        unseen = np.setdiff1d(np.arange(len(labels)), seen)
        cycle = ActiveLearningCycle(querier=Max(), classifier=SVM(random_state=seed),
                                    feature_extractor=Tfidf(columns=["title"]))
        # The entire candidate pool is visible. Only the seed labels go into fit.
        features = cycle.transform(records)
        cycle.fit(features[seen], labels[seen])
        order = unseen[cycle.rank(features[unseen])]
        entry = dict(seed=seed, initial=[rows[i][0] for i in seen])
        for label, indices in [("screening_table", unseen), ("random", rng.permutation(unseen)),
                               ("asreview", order)]:
            if sorted(indices) != list(unseen):
                raise ValueError("Incomplete ranking or seed contamination")
            entry[label] = dict(ids=[rows[i][0] for i in indices[:10]],
                                positives=int(labels[indices[:10]].sum()))
        results.append(entry)
    return results


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(json.dumps(rank(), indent=2) + "\n")
