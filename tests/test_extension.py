import sys
from unittest import mock

import pytest
from mopidy import exceptions

from mopidy_alsamixer import Extension, mixer


def test_get_default_config():
    ext = Extension()

    config = ext.get_default_config()

    assert "[alsamixer]" in config
    assert "enabled = true" in config
    assert "device = default" in config
    assert "card =" in config
    assert "control = Master" in config

    schema = ext.get_config_schema()

    assert "device" in schema
    assert "card" in schema
    assert "control" in schema


def test_validate_environment():
    ext = Extension()

    ext.validate_environment()


def test_validate_environment_without_pyalsaaudio():
    ext = Extension()

    with (
        mock.patch.dict(sys.modules, {"alsaaudio": None}),
        pytest.raises(exceptions.ExtensionError, match="pyalsaaudio"),
    ):
        ext.validate_environment()


def test_setup():
    ext = Extension()
    registry = mock.Mock()

    ext.setup(registry)

    registry.add.assert_called_once_with("mixer", mixer.AlsaMixer)
