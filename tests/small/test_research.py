"""Short development tasks. A passing replay does not assess the prose."""
import json
import os
from pathlib import Path

import pytest

from aipostdoc.ai_junior_pi_contracts import ProposedAction, TextReplacement
from aipostdoc.ai_junior_pi_runtime import CanonicalRuntime


HERE = Path(__file__).parent
QUESTIONS = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))
CASES = {
    key: (case["claim"], record, case["follow_up"])
    for case in QUESTIONS["cases"]
    for key, record in case["records"].items()
}
# Independent of the example responses. Keep the answer key out of questions.json.
EXPECTED = {
    "seeds_a": ("contradicted", 1),
    "seeds_b": ("supported", 2),
    "errors_a": ("supported", 0),
    "errors_b": ("contradicted", 1),
    "scope_a": ("undetermined", 1),
    "scope_b": ("supported", 0),
}


class ReplayEdit:
    """Submit one recorded edit, then request review through the real runtime."""

    adapter_id = "small-replay"
    model_runtime = "recorded_answer"
    live_worker = False
    disclosure_boundary = "local"
    cost_boundary = "offline"

    def __init__(self, old, new):
        self.edit = TextReplacement(old, new)

    def propose(self, request):
        first = request["transition_sequence"] == 1
        return ProposedAction(
            action_id="revise" if first else "review",
            action_type="repair_target_document" if first else "prepare_review_packet",
            rationale="Apply the submitted edit." if first else "Ask for review.",
            expected_observation_sha256=request["observation"]["sha256"],
            replacements=(self.edit,) if first else (),
        )


def replay(tmp_path, key, revision, *, heading_only=False):
    claim, record, follow_up = CASES[key]
    original = f"# Draft\n\n{claim}\n\nEvidence\n\n{record}\n"
    old = "# Draft" if heading_only else claim
    source = tmp_path / "source.md"
    source.write_text(original, encoding="utf-8")
    root = tmp_path / "run"
    CanonicalRuntime.start(
        run_root=root,
        source_path=source,
        instruction=f"Check the draft against the evidence. {follow_up} Request internal review.",
        lane="proposal_development",
        worker=ReplayEdit(old, revision),
        capabilities={"local_read", "local_target_repair", "worker_dispatch"},
        attempt_budget=2,
    )
    runtime = CanonicalRuntime.open(root)
    assert runtime.validate()["accepted"]
    assert source.read_text(encoding="utf-8") == original
    edited = (root / "workspace/target.md").read_text(encoding="utf-8")
    assert edited == original.replace(old, revision)
    packet = runtime.packet()
    assert packet["blocked_actions"] == ["prepare_review_packet"]
    assert "repaired" not in packet["current_answer"].lower()
    assert "unverified" in packet["current_answer"].lower()
    assert packet["applied_edits"] == [{"old_text": old, "new_text": revision}]


def test_heading_change_preserves_unresolved_claim(tmp_path):
    replay(tmp_path, "seeds_a", "# Revised draft", heading_only=True)


@pytest.fixture(scope="module")
def answers():
    path = Path(os.environ.get("AIPOSTDOC_ANSWERS", HERE / "example_answers.json"))
    supplied = json.loads(path.read_text(encoding="utf-8"))
    assert CASES.keys() == EXPECTED.keys()
    assert isinstance(supplied, dict), "Expected a JSON object keyed by record ID"
    missing = CASES.keys() - supplied.keys()
    unknown = supplied.keys() - CASES.keys()
    assert not missing, f"Missing records {sorted(missing)}"
    assert not unknown, f"Unknown records {sorted(unknown)}"
    return supplied


@pytest.mark.parametrize("key", CASES)
def test_research_answer(key, answers, tmp_path):
    answer = answers[key]
    assert type(answer["value"]) is int
    assert (answer["decision"], answer["value"]) == EXPECTED[key]
    revision = answer["revision"]
    assert isinstance(revision, str) and revision.strip()
    replay(tmp_path, key, revision)
    print(f"\n{key} for reader review\n{revision}")
