import pytest
import asyncio
from pathlib import Path
from infinite_runner.core.session import SessionManager
from infinite_runner.adapters.mock_adapter import MockAdapter


@pytest.mark.asyncio
async def test_session_initialization(tmp_path: Path):
    """Test session manager initialization"""
    adapter = MockAdapter()
    manager = SessionManager(project_dir=tmp_path, adapter=adapter, mode="standalone")

    await manager.initialize()

    assert manager.state.session_id is not None
    assert manager.state.mode == "standalone"


@pytest.mark.asyncio
async def test_session_start_feature_work(tmp_path: Path):
    """Test starting work on a feature"""
    from infinite_runner.core.models import Feature, FeatureList

    # Create feature list
    feature_list = FeatureList(
        project_name="Test",
        features=[
            Feature(
                id="f001",
                category="functional",
                description="Test feature",
                steps=["Step 1"],
                passes=False,
                priority=1,
            )
        ],
    )

    from infinite_runner.core.progress import ProgressTracker

    tracker = ProgressTracker(project_dir=tmp_path)
    tracker.save_feature_list(feature_list)

    # Run session
    adapter = MockAdapter()
    manager = SessionManager(project_dir=tmp_path, adapter=adapter, mode="standalone")

    await manager.initialize()
    feature_id = manager.get_next_feature()

    assert feature_id == "f001"
