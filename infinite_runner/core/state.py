import json
from pathlib import Path
from datetime import datetime
from uuid import uuid4
from infinite_runner.core.models import SessionState


class StateManager:
    """Manages session state and checkpoints"""

    STATE_DIR = ".infinite-runner"
    STATE_FILE = "state.json"
    CHECKPOINTS_DIR = "checkpoints"

    def __init__(self, project_dir: Path):
        self.project_dir = project_dir
        self.state_dir = project_dir / self.STATE_DIR
        self.state_file = self.state_dir / self.STATE_FILE
        self.checkpoints_dir = self.state_dir / self.CHECKPOINTS_DIR

        # Ensure directories exist
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.checkpoints_dir.mkdir(parents=True, exist_ok=True)

    def save_state(self, state: SessionState) -> None:
        """Save current session state"""
        state.last_update = datetime.utcnow().isoformat() + "Z"
        with open(self.state_file, "w") as f:
            f.write(state.model_dump_json(indent=2))

    def load_state(self) -> SessionState:
        """Load session state"""
        if not self.state_file.exists():
            raise FileNotFoundError("No state file found")

        with open(self.state_file, "r") as f:
            data = json.load(f)

        return SessionState(**data)

    def create_checkpoint(self, feature_id: str, message: str) -> str:
        """Create a checkpoint"""
        checkpoint_id = f"cp_{uuid4().hex[:8]}"

        # Load or create default state
        try:
            current_state = self.load_state()
        except FileNotFoundError:
            current_state = SessionState(mode="unknown", adapter="unknown")

        checkpoint = {
            "checkpoint_id": checkpoint_id,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "feature_id": feature_id,
            "message": message,
            "state": current_state.model_dump(),
        }

        checkpoint_file = self.checkpoints_dir / f"{checkpoint_id}.json"
        with open(checkpoint_file, "w") as f:
            f.write(json.dumps(checkpoint, indent=2))

        return checkpoint_id

    def restore_checkpoint(self, checkpoint_id: str) -> SessionState:
        """Restore state from checkpoint"""
        checkpoint_file = self.checkpoints_dir / f"{checkpoint_id}.json"

        if not checkpoint_file.exists():
            raise FileNotFoundError(f"Checkpoint not found: {checkpoint_id}")

        with open(checkpoint_file, "r") as f:
            data = json.load(f)

        state_data = data["state"]
        return SessionState(**state_data)

    def list_checkpoints(self) -> list:
        """List all checkpoints"""
        checkpoints = []
        for checkpoint_file in self.checkpoints_dir.glob("*.json"):
            with open(checkpoint_file, "r") as f:
                data = json.load(f)
                checkpoints.append(data)

        return sorted(checkpoints, key=lambda x: x["timestamp"])
