from aipostdoc.scholarly_harness.cli import _parser, main


def test_package_cli_help_is_available() -> None:
    try:
        main(["--help"])
    except SystemExit as error:
        assert error.code == 0


def test_readback_cli_exposes_author_verifier_and_parent_modes() -> None:
    parser = _parser()
    for kind in ("author", "verifier", "parent"):
        args = parser.parse_args(["readback", "--store", "run.sqlite3", "--node-id", "section-001", "--kind", kind])
        assert args.kind == kind


def test_h7_live_command_requires_explicit_frozen_call_ceiling() -> None:
    parser = _parser()
    args = parser.parse_args(["h7-run-next", "--run-dir", "/tmp/h7", "--authorize-up-to", "66"])
    assert args.authorize_up_to == 66
