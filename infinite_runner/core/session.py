from pathlib import Path
from infinite_runner.adapters.base_adapter import BaseAdapter
from infinite_runner.core.models import SessionState
from infinite_runner.core.state import StateManager
from infinite_runner.core.progress import ProgressTracker


class SessionManager:
    """Manages a single session with adapter coordination"""

    def __init__(
        self, project_dir: Path, adapter: BaseAdapter, mode: str = "standalone"
    ):
        self.project_dir = project_dir
        self.adapter = adapter
        self.mode = mode
        self.state_manager = StateManager(project_dir)
        self.progress_tracker = ProgressTracker(project_dir)
        self.state: SessionState = None

    async def initialize(self) -> None:
        """Initialize the session"""
        # Initialize adapter
        await self.adapter.initialize({})

        # Load or create state
        try:
            self.state = self.state_manager.load_state()
        except FileNotFoundError:
            self.state = SessionState(
                mode=self.mode,
                adapter=type(self.adapter).__name__.lower().replace("adapter", ""),
            )
            self.state_manager.save_state(self.state)

    def get_next_feature(self) -> str:
        """Get the next feature to work on"""
        return self.progress_tracker.get_next_feature()

    async def run_session(self) -> None:
        """Run a single session iteration"""
        # Get next feature
        feature_id = self.get_next_feature()

        if feature_id is None:
            print("All features complete!")
            return

        # Update state
        self.state.current_feature_id = feature_id
        self.state.iteration += 1
        self.state_manager.save_state(self.state)

        # Send prompt to agent
        prompt = f"Work on feature {feature_id}"
        async for message in self.adapter.send_message(prompt):
            print(message.content, end="")

    async def cleanup(self) -> None:
        """Cleanup session"""
        await self.adapter.cleanup()
