import pytest
from pathlib import Path
from infinite_runner.core.state import StateManager
from infinite_runner.core.models import SessionState


def test_save_state(tmp_path: Path):
    """Test saving session state"""
    state = SessionState(
        session_id="test-123",
        mode="standalone",
        adapter="opencode",
        iteration=1,
        current_feature_id="f001",
    )

    manager = StateManager(project_dir=tmp_path)
    manager.save_state(state)

    state_file = tmp_path / ".infinite-runner" / "state.json"
    assert state_file.exists()


def test_load_state(tmp_path: Path):
    """Test loading session state"""
    state = SessionState(
        session_id="test-123", mode="standalone", adapter="opencode", iteration=1
    )

    manager = StateManager(project_dir=tmp_path)
    manager.save_state(state)

    loaded = manager.load_state()
    assert loaded.session_id == "test-123"
    assert loaded.mode == "standalone"


def test_create_checkpoint(tmp_path: Path):
    """Test creating a checkpoint"""
    manager = StateManager(project_dir=tmp_path)
    checkpoint_id = manager.create_checkpoint("f001", "feature complete")

    checkpoint_file = (
        tmp_path / ".infinite-runner" / "checkpoints" / f"{checkpoint_id}.json"
    )
    assert checkpoint_file.exists()


def test_restore_checkpoint(tmp_path: Path):
    """Test restoring from checkpoint"""
    state = SessionState(
        session_id="test-123",
        mode="standalone",
        adapter="opencode",
        iteration=1,
        current_feature_id="f001",
    )

    manager = StateManager(project_dir=tmp_path)
    manager.save_state(state)

    checkpoint_id = manager.create_checkpoint("f001", "complete")

    # Restore
    restored_state = manager.restore_checkpoint(checkpoint_id)
    assert restored_state.current_feature_id == "f001"
