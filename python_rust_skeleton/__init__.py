"""Python package with Rust backend using PyO3."""

from ._core import add, multiply

__version__ = "0.1.0"
__all__ = ["add", "multiply"]