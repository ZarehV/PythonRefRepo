"""Shared pytest fixtures and configuration.

Add project-wide fixtures here. Test-specific fixtures belong in the test file itself
or in a conftest.py closer to the tests that use them.
"""
import pytest


# ---------------------------------------------------------------------------
# Example fixture — remove or replace with your own
# ---------------------------------------------------------------------------
@pytest.fixture
def example_fixture() -> dict[str, str]:
    """Return a sample data dict for use in tests."""
    return {"key": "value"}
