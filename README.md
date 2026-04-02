# Python Rust Skeleton

A skeleton project demonstrating Python packages with Rust backends using
PyO3 and maturin.

## Features

- Python frontend with Rust implementation
- PyO3 bindings for seamless integration
- maturin build system
- uv package management
- pytest test suite

## Installation

### Development Setup

```bash
# Install Rust (if not already installed)
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

# Clone and setup
git clone <repo-url>
cd python-rust-skeleton

# Install dependencies and build
uv sync --extra dev
maturin develop
```

### From Source

```bash
pip install maturin
maturin build --release
pip install target/wheels/*.whl
```

## Usage

```python
from python_rust_skeleton import add, multiply

# Use Rust-implemented functions from Python
result = add(10, 20)  # Returns 30
product = multiply(2.5, 4.0)  # Returns 10.0
```

## Testing

```bash
# Run tests
pytest

# Or with uv
uv run pytest
```

## Development

### Building

```bash
# Development build (debug)
maturin develop

# Release build
maturin build --release
```

### Project Structure

```
├── Cargo.toml          # Rust package configuration
├── pyproject.toml      # Python package configuration
├── src/
│   └── lib.rs          # Rust implementation
├── python/
│   └── python_rust_skeleton/
│       └── __init__.py # Python module
└── tests/
    └── test_core.py    # Test suite
```

## Requirements

- Python ≥ 3.8
- Rust ≥ 1.60
- maturin ≥ 1.0

*Authored by Jny*