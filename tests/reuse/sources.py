"""Fetch only the published files used by the optional comparison. No package install."""

from hashlib import sha256
import json
import os
from pathlib import Path
from urllib.request import urlopen


HERE = Path(__file__).resolve().parent
SURVEY = HERE.parents[1] / "docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14"
CACHE = Path(os.environ.get("AIPOSTDOC_REUSE_CACHE", HERE / ".cache"))
FILES = {
    "pivots": "pivots.py",
    "scifact": "scifact/metrics.py",
    "checklist": "expect.py",
    "contrast": "consistency.py",
    "flaws": "flaws.py",
    "whatworked": "episode.py",
    "citations": "guard.py",
    "aris": "aris.py",
}


def pinned_files():
    records = {}
    for folder in (SURVEY, SURVEY / "extension"):
        for line in (folder / "implementation_registry.jsonl").read_text().splitlines():
            record = json.loads(line)
            records[record["id"]] = record
    for name, path in FILES.items():
        record = records[name]
        yield CACHE / path, record["source"], record["sha256"]
    yield (
        CACHE / "scifact/data.py",
        records["scifact"]["source"].replace("metrics.py", "data.py"),
        "b413aedc068d980520e9a54870591738d9833ca6e24614742ad070b7edcc3ca5",
    )


def check_sources(fetch=False, only=None):
    for path, url, expected in pinned_files():
        if only is not None and path.name not in only:
            continue
        if not path.exists() and not fetch:
            raise FileNotFoundError(f"Missing {path.name}. Run python3 tests/reuse/sources.py first.")
        if path.exists():
            data = path.read_bytes()
        else:
            with urlopen(url, timeout=30) as response:
                data = response.read()
        if sha256(data).hexdigest() != expected:
            raise ValueError(f"Source differs from recorded SHA-256 for {url}")
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)


if __name__ == "__main__":
    check_sources(fetch=True)
    print("All pinned files present and verified.")
