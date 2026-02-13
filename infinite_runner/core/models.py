from datetime import datetime
from typing import List, Optional
from uuid import uuid4
from pydantic import BaseModel, Field


class Feature(BaseModel):
    """Represents a single feature/test case"""

    id: str = Field(..., description="Unique feature identifier")
    category: str = Field(..., description="Feature category: functional or style")
    description: str = Field(..., description="Feature description")
    steps: List[str] = Field(..., description="Testing steps")
    passes: bool = Field(default=False, description="Whether feature passes")
    priority: int = Field(default=1, description="Priority (lower = higher priority)")
    screenshots: List[str] = Field(default_factory=list, description="Screenshot paths")
    notes: str = Field(default="", description="Additional notes")


class FeatureList(BaseModel):
    """Complete feature list for a project"""

    version: str = Field(default="1.0")
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    project_name: str = Field(..., description="Project name")
    features: List[Feature] = Field(..., description="List of features")


class SessionState(BaseModel):
    """Current session state"""

    session_id: str = Field(default_factory=lambda: str(uuid4()))
    mode: str = Field(..., description="Session mode: standalone or opencode")
    adapter: str = Field(..., description="Adapter type: opencode, anthropic, openai")
    current_feature_id: Optional[str] = Field(
        None, description="Current feature being worked on"
    )
    iteration: int = Field(default=1, description="Session iteration number")
    context_used: int = Field(default=0, description="Context tokens used")
    max_context: int = Field(default=200000, description="Maximum context tokens")
    last_checkpoint: Optional[str] = Field(None, description="Last checkpoint ID")
    start_time: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    last_update: str = Field(
        default_factory=lambda: datetime.utcnow().isoformat() + "Z"
    )
