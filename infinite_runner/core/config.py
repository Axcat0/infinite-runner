import json
from pathlib import Path
from typing import Optional
from pydantic import BaseModel, Field


class SessionConfig(BaseModel):
    """Session configuration"""

    timeout_minutes: int = Field(default=30, ge=1)
    max_context: int = Field(default=200000, ge=10000)
    context_warning_threshold: float = Field(default=0.8, ge=0.1, le=1.0)


class FeaturesConfig(BaseModel):
    """Features configuration"""

    count: int = Field(default=200, ge=10)
    priority: str = Field(default="fundamental_first")


class Config(BaseModel):
    """Global configuration"""

    adapter: str = Field(default="mock")  # mock, opencode, anthropic, openai
    mode: str = Field(default="standalone")  # standalone, opencode
    session: SessionConfig = Field(default_factory=SessionConfig)
    features: FeaturesConfig = Field(default_factory=FeaturesConfig)


CLASSIC_CONFIG_FILE = ".infinite-runner-config.json"


def load_config(project_dir: Optional[Path] = None) -> Config:
    """Load configuration from file or use defaults"""
    config_file = None

    if project_dir:
        config_file = project_dir / CLASSIC_CONFIG_FILE

    if config_file and config_file.exists():
        with open(config_file, "r") as f:
            data = json.load(f)
        return Config(**data)

    return Config()
