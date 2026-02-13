import json
from pathlib import Path
from typing import Tuple
from infinite_runner.core.models import FeatureList


class ProgressTracker:
    """Manages feature list and progress tracking"""

    DEFAULT_FEATURE_FILE = "feature_list.json"

    def __init__(self, project_dir: Path, feature_file: str = DEFAULT_FEATURE_FILE):
        self.project_dir = project_dir
        self.feature_file_path = project_dir / feature_file

    def load_feature_list(self) -> FeatureList:
        """Load feature_list.json"""
        if not self.feature_file_path.exists():
            raise FileNotFoundError(f"Feature file not found: {self.feature_file_path}")

        with open(self.feature_file_path, "r") as f:
            data = json.load(f)

        return FeatureList(**data)

    def save_feature_list(self, feature_list: FeatureList) -> None:
        """Save feature_list.json"""
        with open(self.feature_file_path, "w") as f:
            f.write(feature_list.model_dump_json(indent=2))

    def count_progress(self) -> Tuple[int, int]:
        """Count passing tests and total tests"""
        try:
            feature_list = self.load_feature_list()
            passing = sum(1 for f in feature_list.features if f.passes)
            total = len(feature_list.features)
            return passing, total
        except FileNotFoundError:
            return 0, 0

    def update_feature_status(self, feature_id: str, passes: bool) -> None:
        """Update pass status of a specific feature"""
        feature_list = self.load_feature_list()

        for feature in feature_list.features:
            if feature.id == feature_id:
                feature.passes = passes
                break
        else:
            raise ValueError(f"Feature not found: {feature_id}")

        self.save_feature_list(feature_list)

    def get_next_feature(self) -> str:
        """Get ID of the highest-priority incomplete feature"""
        feature_list = self.load_feature_list()

        # Filter incomplete features
        incomplete = [f for f in feature_list.features if not f.passes]

        if not incomplete:
            return None

        # Sort by priority
        incomplete.sort(key=lambda f: f.priority)

        return incomplete[0].id
