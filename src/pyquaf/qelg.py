"""Compatibility shim forwarding to ``pymaths.quad.qelg``."""

import importlib as _importlib
import sys as _sys

_sys.modules[__name__] = _importlib.import_module("pymaths.quad.qelg")
