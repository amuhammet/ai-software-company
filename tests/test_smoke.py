import importlib


def test_app_imports():
    release_mod = importlib.import_module("app.release")
    assert hasattr(release_mod, "ReleaseManager")
