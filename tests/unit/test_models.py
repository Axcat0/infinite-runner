import pytest
from pydantic import ValidationError
from infinite_runner.core.models import Feature, FeatureList, SessionState


def test_feature_creation():
    """Test creating a valid Feature model"""
    feature = Feature(
        id="f001",
        category="functional",
        description="User can login",
        steps=["Step 1", "Step 2"],
        passes=False,
        priority=1,
    )
    assert feature.id == "f001"
    assert feature.category == "functional"
    assert not feature.passes


def test_feature_list_from_dict():
    """Test creating FeatureList from dictionary"""
    data = {
        "version": "1.0",
        "created_at": "2025-02-13T18:00:00Z",
        "project_name": "Test App",
        "features": [
            {
                "id": "f001",
                "category": "functional",
                "description": "Test feature",
                "steps": ["Step 1"],
                "passes": False,
                "priority": 1,
                "screenshots": [],
                "notes": "",
            }
        ],
    }
    feature_list = FeatureList(**data)
    assert len(feature_list.features) == 1
    assert feature_list.features[0].id == "f001"


def test_session_state_creation():
    """Test creating SessionState"""
    state = SessionState(
        session_id="test-session", mode="standalone", adapter="opencode", iteration=1
    )
    assert state.session_id == "test-session"
    assert state.mode == "standalone"
