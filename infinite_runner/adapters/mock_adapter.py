import asyncio
from typing import Dict, List, Iterator
from infinite_runner.adapters.base_adapter import (
    BaseAdapter,
    ToolDefinition,
    ToolResult,
    AssistantMessage,
)


class MockAdapter(BaseAdapter):
    """Mock adapter for testing without real API"""

    def __init__(self):
        self.initialized = False
        self.calls = []

    async def initialize(self, config: Dict) -> None:
        """Initialize mock adapter"""
        await asyncio.sleep(0.01)  # Simulate async work
        self.initialized = True
        self.calls.append(("initialize", config))

    async def send_message(self, message: str) -> Iterator[AssistantMessage]:
        """Simulate streaming response"""
        self.calls.append(("send_message", message))

        # Simulate streaming response
        yield AssistantMessage(content="I'll help you with: ", is_end=False)
        await asyncio.sleep(0.01)
        yield AssistantMessage(content=message, is_end=False)
        await asyncio.sleep(0.01)
        yield AssistantMessage(content="\nWorking on feature...", is_end=False)
        yield AssistantMessage(content="\nTASK_COMPLETE", is_end=True)

    def get_available_tools(self) -> List[ToolDefinition]:
        """Return mock tool list"""
        return [
            ToolDefinition(
                name="read", description="Read a file", parameters={"path": "string"}
            ),
            ToolDefinition(
                name="write",
                description="Write a file",
                parameters={"path": "string", "content": "string"},
            ),
            ToolDefinition(
                name="bash",
                description="Run bash command",
                parameters={"command": "string"},
            ),
        ]

    async def call_tool(self, tool_name: str, params: Dict) -> ToolResult:
        """Simulate tool call"""
        self.calls.append(("call_tool", tool_name, params))

        await asyncio.sleep(0.01)

        if tool_name == "read":
            return ToolResult(
                success=True, output=f"Mock content from {params.get('path')}"
            )
        elif tool_name == "write":
            return ToolResult(
                success=True, output=f"Mock write to {params.get('path')}"
            )
        elif tool_name == "bash":
            return ToolResult(success=True, output=f"Mock command output")
        else:
            return ToolResult(success=False, error=f"Unknown tool: {tool_name}")

    def is_task_complete(self, response: str) -> bool:
        """Check for completion marker"""
        return "TASK_COMPLETE" in response

    async def cleanup(self) -> None:
        """Cleanup mock adapter"""
        self.initialized = False
        self.calls = []
