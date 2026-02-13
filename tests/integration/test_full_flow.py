import pytest
import asyncio
from pathlib import Path
from infinite_runner.adapters.mock_adapter import MockAdapter
from infinite_runner.core.session import SessionManager
from infinite_runner.core.models import Feature, FeatureList
from infinite_runner.core.progress import ProgressTracker


@pytest.mark.asyncio
async def test_full_session_flow(tmp_path: Path):
    """Test complete session flow from init to completion"""
    # Create feature list
    feature_list = FeatureList(
        project_name="Test App",
        features=[
            Feature(
                id="f001",
                category="functional",
                description="First feature",
                steps=["Step 1", "Step 2", "Step 3"],
                passes=False,
                priority=1,
            ),
            Feature(
                id="f002",
                category="functional",
                description="Second feature",
                steps=["Step 1"],
                passes=False,
                priority=2,
            ),
        ],
    )

    # Save feature list
    tracker = ProgressTracker(project_dir=tmp_path)
    tracker.save_feature_list(feature_list)

    # Initialize adapter
    adapter = MockAdapter()

    # Create session manager
    manager = SessionManager(project_dir=tmp_path, adapter=adapter, mode="standalone")

    # Initialize session
    await manager.initialize()

    # Verify state
    assert manager.state.session_id is not None
    assert manager.state.mode == "standalone"

    # Get next feature
    feature_id = manager.get_next_feature()
    assert feature_id == "f001"

    # Run session
    await manager.run_session()

    # Cleanup
    await manager.cleanup()

    # Verify persistence
    passing, total = tracker.count_progress()
    assert passing == 0  # Mock doesn't actually change state
    assert total == 2


@pytest.mark.asyncio
async def test_checkpoint_flow(tmp_path: Path):
    """Test checkpoint creation and restoration"""
    # Setup
    feature_list = FeatureList(
        project_name="Test",
        features=[
            Feature(
                id="f001",
                category="functional",
                description="Test",
                steps=["Step 1"],
                passes=False,
                priority=1,
            )
        ],
    )

    tracker = ProgressTracker(project_dir=tmp_path)
    tracker.save_feature_list(feature_list)

    adapter = MockAdapter()
    manager = SessionManager(project_dir=tmp_path, adapter=adapter, mode="standalone")

    await manager.initialize()

    # Set current feature before creating checkpoint
    manager.state.current_feature_id = "f001"
    manager.state_manager.save_state(manager.state)

    # Create checkpoint
    checkpoint_id = manager.state_manager.create_checkpoint("f001", "Test checkpoint")

    # Restore
    restored_state = manager.state_manager.restore_checkpoint(checkpoint_id)

    assert restored_state.current_feature_id == "f001"

    await manager.cleanup()


@pytest.mark.asyncio
async def test_adapter_factory_integration(tmp_path: Path):
    """Test adapter factory in integration context"""
    from infinite_runner.adapters.adapter_factory import AdapterFactory

    factory = AdapterFactory()
    adapter = factory.create("mock", {})

    assert isinstance(adapter, MockAdapter)

    # Test with session
    feature_list = FeatureList(
        project_name="Test",
        features=[
            Feature(
                id="f001",
                category="functional",
                description="Test",
                steps=["Step 1"],
                passes=False,
                priority=1,
            )
        ],
    )

    tracker = ProgressTracker(project_dir=tmp_path)
    tracker.save_feature_list(feature_list)

    manager = SessionManager(project_dir=tmp_path, adapter=adapter, mode="standalone")

    await manager.initialize()
    assert manager.state.adapter == "mock"
    await manager.cleanup()
