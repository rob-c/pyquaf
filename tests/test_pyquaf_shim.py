"""Verify pyquaf forwards cleanly to pymaths.quad."""

import importlib

def test_shim_forwards() -> None:
    assert importlib.import_module("pyquaf") is importlib.import_module("pymaths.quad")
