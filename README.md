# Infinite Runner

A dual-mode long-running autonomous AI development system that works across multiple context windows.

## Features

- **Dual Mode Architecture**: Standalone CLI + OpenCode Plugin
- **OpenCode Priority**: Deep integration with OpenCode API
- **State Persistence**: Automatic checkpoint and recovery
- **Progress Tracking**: Feature-based development with completion tracking
- **Error Recovery**: Robust error handling with automatic retry

## Quick Start

### Standalone Mode

```bash
# Install
pip install -r requirements.txt

# Initialize project
python -m infinite_runner.standalone.cli init --spec spec.txt --project my_app

# Run agent
python -m infinite_runner.standalone.cli run --project my_app
```

### OpenCode Plugin Mode

```bash
# Install plugin
opencode plugin install infinite-runner/opencode_plugin

# In OpenCode
/infinite-start path/to/spec.txt
```

## Architecture

```
infinite_runner/
├── core/              # Core logic (model-agnostic)
│   ├── models.py      # Data models
│   ├── progress.py    # Progress tracking
│   ├── state.py       # State persistence
│   ├── session.py     # Session management
│   └── config.py      # Configuration
├── adapters/          # Model adapters
│   ├── base_adapter.py
│   ├── mock_adapter.py
│   └── adapter_factory.py
├── standalone/        # CLI tools
│   └── cli.py
└── opencode_plugin/   # OpenCode integration
    ├── initializer.md
    ├── coding.md
    └── manifest.json
```

## Development

```bash
# Run tests
pytest tests/

# Format code
black infinite_runner/
ruff check infinite_runner/

# Type check
mypy infinite_runner/
```

## Documentation

- [Design Document](docs/plans/2025-02-13-infinite-runner-design.md)
- [Implementation Plan](docs/plans/2025-02-13-infinite-runner-implementation.md)
- [API Reference](docs/API.md)
- [Contributing](CONTRIBUTING.md)

## License

MIT License
