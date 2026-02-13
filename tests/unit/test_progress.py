import pytest
from pathlib import Path
from infinite_runner.core.progress import ProgressTracker
from infinite_runner.core.models import Feature, FeatureList


def test_load_feature_list(tmp_path: Path):
    """Test loading feature_list.json"""
    feature_file = tmp_path / "feature_list.json"
    feature_file.write_text("""{
        "version": "1.0",
        "created_at": "2025-02-13T18:00:00Z",
        "project_name": "Test",
        "features": [
            {
                "id": "f001",
                "category": "functional",
                "description": "Test",
                "steps": ["Step 1"],
                "passes": false,
                "priority": 1,
                "screenshots": [],
                "notes": ""
            }
        ]
    }""")

    tracker = ProgressTracker(project_dir=tmp_path)
    feature_list = tracker.load_feature_list()

    assert len(feature_list.features) == 1
    assert feature_list.features[0].id == "f001"


def test_save_feature_list(tmp_path: Path):
    """Test saving feature_list.json"""
    feature_file = tmp_path / "feature_list.json"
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

    assert feature_file.exists()
    loaded = tracker.load_feature_list()
    assert loaded.project_name == "Test"


def test_count_passing_tests(tmp_path: Path):
    """Test counting passing vs total tests"""
    feature_file = tmp_path / "feature_list.json"
    feature_file.write_text("""{
        "version": "1.0",
        "created_at": "2025-02-13T18:00:00Z",
        "project_name": "Test",
        "features": [
            {
                "id": "f001",
                "category": "functional",
                "description": "Test 1",
                "steps": ["Step 1"],
                "passes": true,
                "priority": 1,
                "screenshots": [],
                "notes": ""
            },
            {
                "id": "f002",
                "category": "functional",
                "description": "Test 2",
                "steps": ["Step 1"],
                "passes": false,
                "priority": 2,
                "screenshots": [],
                "notes": ""
            }
        ]
    }""")

    tracker = ProgressTracker(project_dir=tmp_path)
    passing, total = tracker.count_progress()

    assert passing == 1
    assert total == 2


def test_update_feature_status(tmp_path: Path):
    """Test updating feature pass status"""
    feature_file = tmp_path / "feature_list.json"
    feature_file.write_text("""{
        "version": "1.0",
        "created_at": "2025-02-13T18:00:00Z",
        "project_name": "Test",
        "features": [
            {
                "id": "f001",
                "category": "functional",
                "description": "Test",
                "steps": ["Step 1"],
                "passes": false,
                "priority": 1,
                "screenshots": [],
                "notes": ""
            }
        ]
    }""")

    tracker = ProgressTracker(project_dir=tmp_path)
    tracker.update_feature_status("f001", passes=True)

    feature_list = tracker.load_feature_list()
    assert feature_list.features[0].passes is True
