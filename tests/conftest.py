"""Test configuration and fixtures."""

import habluetooth.util as habluetooth_util
import pytest
from unittest.mock import MagicMock


if not hasattr(habluetooth_util, "recover_adapter"):
    def _recover_adapter(*_args, **_kwargs):
        raise RuntimeError("Unexpected call to the removed recover_adapter API")

    habluetooth_util.recover_adapter = _recover_adapter


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations, request):
    """Enable custom integrations for component tests."""
    if "component" in str(request.fspath):
        enable_custom_integrations


@pytest.fixture
def hass():
    """Mock Home Assistant instance for unit tests."""
    return MagicMock()