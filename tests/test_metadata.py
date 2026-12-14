import importlib


def test_package_importable() -> None:
    mod = importlib.import_module('markdownforge')
    assert mod is not None
