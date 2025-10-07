"""
Shim module so the Azure Functions host can still import `function_app`
at the project root. The real app and handlers live under `src/`.
"""

from src.function_app import app, http_trigger  # re-export for tests/imports

