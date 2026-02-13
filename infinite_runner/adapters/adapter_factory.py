from typing import Dict
from infinite_runner.adapters.base_adapter import BaseAdapter
from infinite_runner.adapters.mock_adapter import MockAdapter


class AdapterFactory:
    """Factory for creating adapters"""

    _adapters = {
        "mock": MockAdapter,
        # OpenCode and others will be added later
    }

    @classmethod
    def create(cls, adapter_type: str, config: Dict) -> BaseAdapter:
        """Create an adapter instance"""
        adapter_class = cls._adapters.get(adapter_type)

        if adapter_class is None:
            available = ", ".join(cls._adapters.keys())
            raise ValueError(
                f"Unknown adapter type: {adapter_type}. Available: {available}"
            )

        return adapter_class(**config)

    @classmethod
    def register_adapter(cls, name: str, adapter_class: type) -> None:
        """Register a new adapter"""
        cls._adapters[name] = adapter_class
