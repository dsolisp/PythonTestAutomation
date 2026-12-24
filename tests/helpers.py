"""
Shared test helper functions and utilities.

This module contains reusable helper functions used across multiple test files.
Functions here should be generic test utilities, not specific to particular
frameworks or factories (those belong in their respective factory classes).
"""

import contextlib
from collections.abc import Iterator

import pytest


class SoftAssert:
    """Collects assertion failures and reports them together on context exit.

    Mirrors the C# FluentAssertions ``AssertionScope`` and Java soft-assert
    pattern: every check runs even if an earlier one failed, and all failures
    are reported at once instead of stopping at the first.
    """

    def __init__(self) -> None:
        self._failures: list[str] = []

    def check(self, condition: object, message: str = "assertion failed") -> None:
        """Record a failure when ``condition`` is falsy."""
        if not condition:
            self._failures.append(message)

    def equal(
        self,
        actual: object,
        expected: object,
        message: str | None = None,
    ) -> None:
        """Record a failure when ``actual`` does not equal ``expected``."""
        if actual != expected:
            self._failures.append(
                message or f"expected {expected!r} but was {actual!r}",
            )

    def contains(
        self,
        container: object,
        member: object,
        message: str | None = None,
    ) -> None:
        """Record a failure when ``member`` is not in ``container``."""
        if member not in container:  # type: ignore[operator]
            self._failures.append(
                message or f"expected {container!r} to contain {member!r}",
            )

    def not_contains(
        self,
        container: object,
        member: object,
        message: str | None = None,
    ) -> None:
        """Record a failure when ``member`` is in ``container``."""
        if member in container:  # type: ignore[operator]
            self._failures.append(
                message or f"expected {container!r} not to contain {member!r}",
            )

    def assert_all(self) -> None:
        """Raise an aggregated ``AssertionError`` if any check failed."""
        if self._failures:
            joined = "\n".join(f"  - {failure}" for failure in self._failures)
            count = len(self._failures)
            raise AssertionError(f"{count} soft assertion(s) failed:\n{joined}")


@contextlib.contextmanager
def soft_assert() -> Iterator[SoftAssert]:
    """Yield a :class:`SoftAssert`; raise aggregated failures on block exit.

    Example::

        with soft_assert() as check:
            check.check(page.is_visible(), "widget should be visible")
            check.contains("Loaded", page.status())
    """
    checker = SoftAssert()
    yield checker
    checker.assert_all()


def require_database_connection(driver):
    """Fail fast when the legacy ``driver`` fixture shape is missing a DB.

    New database tests should use the ``db_connection`` fixture in
    ``tests/backend/test_database.py`` (in-memory SQLite by default). This
    helper only validates the legacy ``(webdriver, db)`` tuple from ``conftest``.

    A missing connection is a setup error, not an optional environment skip.

    Args:
        driver: Value from the legacy ``driver`` fixture.

    Raises:
        pytest.fail.Exception: When ``driver`` is not ``(webdriver, db)`` with a
            non-``None`` connection.
    """
    if not (
        isinstance(driver, (tuple, list)) and len(driver) > 1 and driver[1] is not None
    ):
        pytest.fail(
            "Database connection required: use the legacy driver fixture that "
            "returns (driver, db) with a live connection, or inject "
            "db_connection from tests/backend/test_database.py",
        )
