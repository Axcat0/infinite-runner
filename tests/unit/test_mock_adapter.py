import pytest
import asyncio
from infinite_runner.adapters.mock_adapter import MockAdapter
from infinite_runner.adapters.base_adapter import ToolDefinition


@pytest.mark.asyncio
async def test_mock_adapter_initialization():
    """Test mock adapter initialization"""
    adapter = MockAdapter()
    await adapter.initialize({"test": "config"})
    assert adapter.initialized is True


@pytest.mark.asyncio
async def test_mock_adapter_send_message():
    """Test mock adapter send_message"""
    adapter = MockAdapter()
    await adapter.initialize({})

    messages = []
    async for msg in adapter.send_message("Hello"):
        messages.append(msg)

    assert len(messages) > 0
    assert messages[0].content != ""


def test_mock_adapter_get_tools():
    """Test mock adapter get available tools"""
    adapter = MockAdapter()
    tools = adapter.get_available_tools()

    assert "read" in [t.name for t in tools]
    assert "write" in [t.name for t in tools]


def test_mock_adapter_is_task_complete():
    """Test mock adapter task completion check"""
    adapter = MockAdapter()

    # Explicit completion marker
    assert adapter.is_task_complete("TASK_COMPLETE") is True

    # Normal response
    assert adapter.is_task_complete("Working on it...") is False
