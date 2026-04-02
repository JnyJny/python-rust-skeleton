"""Tests for core Rust functions."""

import pytest

from python_rust_skeleton import add, multiply


def test_add():
    """Test addition function."""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_multiply():
    """Test multiplication function."""
    assert multiply(2.0, 3.0) == 6.0
    assert multiply(-1.0, 1.0) == -1.0
    assert multiply(0.0, 5.0) == 0.0


def test_add_large_numbers():
    """Test addition with large numbers."""
    result = add(1000000, 2000000)
    assert result == 3000000


def test_multiply_precision():
    """Test multiplication precision."""
    result = multiply(0.1, 0.2)
    assert abs(result - 0.02) < 1e-10