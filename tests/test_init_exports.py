import importlib


def test_init_has_version() -> None:
    if 'markdownforge':
        mod = importlib.import_module('markdownforge')
        assert hasattr(mod, '__version__')
