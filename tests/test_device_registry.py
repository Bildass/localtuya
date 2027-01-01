"""Regression tests for config-entry scoped device lookup (#50)."""

from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from custom_components.localtuya_bildass import common


@pytest.mark.parametrize("disabled", [True, False, None])
@pytest.mark.parametrize("scoped", [True, False])
def test_disabled_device_lookup(monkeypatch, disabled, scoped):
    device = SimpleNamespace(
        _hass=object(),
        _config_entry=SimpleNamespace(entry_id="entry-a"),
        _dev_config_entry={common.CONF_DEVICE_ID: "plug"},
    )
    result = None if disabled is None else SimpleNamespace(disabled=disabled)
    registry = SimpleNamespace(async_get_device=Mock(return_value=result))
    if scoped:
        registry.async_get_device_by_identifier = Mock(return_value=result)
    monkeypatch.setattr(common.dr, "async_get", lambda hass: registry)

    assert common.TuyaDevice._is_disabled_in_registry(device) is bool(disabled)
    identifier = (common.DOMAIN, "local_plug")
    if scoped:
        registry.async_get_device_by_identifier.assert_called_once_with(
            identifier, config_entry_id="entry-a"
        )
        registry.async_get_device.assert_not_called()
    else:
        registry.async_get_device.assert_called_once_with(identifiers={identifier})
