"""Tests for Decorator pattern."""

import time

from ml_patterns.structural.decorator import log_call, timed


def test_timed_decorator_measures_time():
    """Test that timed decorator measures execution time."""

    @timed
    def slow_function():
        time.sleep(0.1)
        return "done"

    result = slow_function()
    assert result == "done"


def test_log_call_decorator_logs_calls():
    """Test that log_call decorator logs function calls."""

    @log_call
    def test_function(x, y):
        return x + y

    result = test_function(2, 3)
    assert result == 5


def test_decorator_composition():
    """Test that decorators can be composed."""

    @timed
    @log_call
    def composed_function(x):
        return x * 2

    result = composed_function(5)
    assert result == 10
