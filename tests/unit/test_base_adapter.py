import pytest
from abc import ABC
from infinite_runner.adapters.base_adapter import (
    BaseAdapter,
    ToolDefinition,
    ToolResult,
)


def test_base_adapter_is_abstract():
    """Base adapter should be abstract"""
    assert issubclass(BaseAdapter, ABC)


def test_cannot_instantiate_base_adapter():
    """Cannot instantiate base adapter directly"""
    with pytest.raises(TypeError):
        BaseAdapter()


def test_tool_definition_creation():
    """Test creating ToolDefinition"""
    tool = ToolDefinition(
        name="test_tool", description="Test tool", parameters={"param1": "value1"}
    )
    assert tool.name == "test_tool"


def test_tool_result_creation():
    """Test creating ToolResult"""
    result_success = ToolResult(success=True, output="Success")
    assert result_success.success is True

    result_failure = ToolResult(success=False, output="", error="Error")
    assert result_failure.success is False
    assert result_failure.error == "Error"
