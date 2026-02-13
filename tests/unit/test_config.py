import pytest
from pathlib import Path
from infinite_runner.core.config import Config, load_config


def test_config_defaults():
    """Test default config values"""
    config = Config()

    assert config.adapter == "mock"
    assert config.mode == "standalone"
    assert config.session.max_context == 200000


def test_load_config_from_file(tmp_path: Path):
    """Test loading config from file"""
    config_file = tmp_path / ".infinite-runner-config.json"
    config_file.write_text("""{
        "adapter": "anthropic",
        "mode": "standalone"
    }""")

    config = load_config(tmp_path)

    assert config.adapter == "anthropic"
    assert config.mode == "standalone"


def test_config_fallback_to_defaults():
    """Test config falls back to defaults when file missing"""
    import tempfile

    with tempfile.TemporaryDirectory() as tmpdir:
        config = load_config(Path(tmpdir))

        assert config.adapter == "mock"
        assert config.mode == "standalone"
