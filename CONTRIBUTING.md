# Contributing to Infinite Runner

Thank you for your interest in contributing!

## Development Setup

```bash
# Clone repository
git clone https://github.com/xxx/infinite-runner.git
cd infinite-runner

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
pip install -e .[dev]
```

## Running Tests

```bash
# All tests
pytest

# Unit tests only
pytest tests/unit/

# With coverage
pytest --cov=infinite_runner tests/

# Specific test file
pytest tests/unit/test_models.py
```

## Code Style

We use Black and Ruff for formatting and linting:

```bash
black infinite_runner/
ruff check infinite_runner/
```

## Adding New Adapters

1. Inherit from `BaseAdapter` in `adapters/base_adapter.py`
2. Implement all abstract methods
3. Register in `AdapterFactory`
4. Add tests in `tests/unit/`

## Pull Request Process

1. Fork the repository
2. Create a feature branch
3. Make your changes with tests
4. Ensure all tests pass
5. Submit a pull request

## Questions?

Open an issue or contact the maintainers.
