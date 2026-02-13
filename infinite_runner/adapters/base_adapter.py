from abc import ABC, abstractmethod
from typing import List, Dict, Optional, Iterator
from pydantic import BaseModel


class ToolDefinition(BaseModel):
    """Definition of an available tool"""

    name: str
    description: str
    parameters: Dict


class ToolResult(BaseModel):
    """Result of a tool call"""

    success: bool
    output: str = ""
    error: Optional[str] = None


class AssistantMessage(BaseModel):
    """Message from the AI assistant"""

    content: str = ""
    tool_calls: List[Dict] = []
    is_end: bool = False


class BaseAdapter(ABC):
    """Abstract base class for model adapters"""

    @abstractmethod
    async def initialize(self, config: Dict) -> None:
        """Initialize the adapter"""
        pass

    @abstractmethod
    async def send_message(self, message: str) -> Iterator[AssistantMessage]:
        """
        Send a message and get streaming response
        Returns async iterator of AssistantMessage
        """
        pass

    @abstractmethod
    def get_available_tools(self) -> List[ToolDefinition]:
        """Get list of available tools"""
        pass

    @abstractmethod
    async def call_tool(self, tool_name: str, params: Dict) -> ToolResult:
        """Call a tool"""
        pass

    @abstractmethod
    def is_task_complete(self, response: str) -> bool:
        """Check if task is complete based on response"""
        pass

    @abstractmethod
    async def cleanup(self) -> None:
        """Clean up resources"""
        pass
