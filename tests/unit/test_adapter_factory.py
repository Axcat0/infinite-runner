import pytest
from infinite_runner.adapters.adapter_factory import AdapterFactory
from infinite_runner.adapters.mock_adapter import MockAdapter


def test_factory_create_mock_adapter():
    """Test creating mock adapter"""
    factory = AdapterFactory()
    adapter = factory.create("mock", {})

    assert isinstance(adapter, MockAdapter)


def test_factory_unknown_adapter():
    """Test unknown adapter raises error"""
    factory = AdapterFactory()

    with pytest.raises(ValueError, match="Unknown adapter"):
        factory.create("unknown", {})
