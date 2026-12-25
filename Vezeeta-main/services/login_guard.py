"""Slows down password guessing. Counters live in memory, one server process."""
import time

from core.exceptions import TooManyAttemptsException

MAX_FAILURES = 5
WINDOW_SECONDS = 300

_failures: dict[str, list[float]] = {}


def _recent(key: str) -> list[float]:
    limit = time.monotonic() - WINDOW_SECONDS
    return [moment for moment in _failures.get(key, []) if moment > limit]


def check(key: str) -> None:
    recent = _recent(key)
    if recent:
        _failures[key] = recent
    else:
        _failures.pop(key, None)
    if len(recent) >= MAX_FAILURES:
        raise TooManyAttemptsException()


def record_failure(key: str) -> None:
    _failures[key] = _recent(key) + [time.monotonic()]


def reset(key: str) -> None:
    _failures.pop(key, None)
