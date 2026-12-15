import pytest

import cli


@pytest.fixture(autouse=True)
def _isolate_daemon_self_heal(monkeypatch, tmp_path):
    """No test may launch a real `daemon-start` (it would rewrite the real
    LaunchAgent), nor write heal state into the real Application Support dir.
    Spawn attempts are recorded in `cli._spawn_calls` instead of raising, so a
    swallowed AssertionError can never hide one."""
    calls = []
    monkeypatch.setattr(cli, "_real_spawn_daemon_start", cli._spawn_daemon_start, raising=False)
    monkeypatch.setenv("SIXNINE_STATE_DIR", str(tmp_path / "state"))
    monkeypatch.setattr(cli, "_spawn_daemon_start", lambda: calls.append(1))
    monkeypatch.setattr(cli, "_spawn_calls", calls, raising=False)
