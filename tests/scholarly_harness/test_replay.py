from pathlib import Path

from aipostdoc.scholarly_harness.replay import run_worker_replay, score_frozen_replay


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness"


def test_development_replay_scores_all_cases_without_false_clean_blocks(tmp_path: Path) -> None:
    replay_path = tmp_path / "replay.json"
    result = run_worker_replay(
        FIXTURES / "worker" / "replay_inputs.json",
        replay_path,
        case_ids={f"c{number:03d}" for number in range(1, 9)},
    )
    assert result.accepted, result.errors
    score = score_frozen_replay(
        replay_path=replay_path,
        manifest_path=FIXTURES / "fixture_manifest.json",
        oracle_path=FIXTURES / "oracle" / "failure_oracles.json",
        partition="development",
        output_path=tmp_path / "score.json",
        detection_floor=1.0,
        false_block_ceiling=0.0,
    )
    assert score.accepted, score.details
