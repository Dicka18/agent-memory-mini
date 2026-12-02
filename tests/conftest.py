"""Shared test setup.

When coverage is requested (`pytest --cov`), tell the coverage subprocess
hook (see the `a1_coverage.pth` file installed with coverage) where the
config file lives, so the CLI subprocesses spawned by `tests/test_cli.py`
are measured too. Without this, `__main__.py` scores 0% because it only
runs inside those subprocesses.
"""

import os
import sys
from pathlib import Path

if any(a == "--cov" or a.startswith("--cov=") for a in sys.argv):
    os.environ.setdefault(
        "COVERAGE_PROCESS_START", str(Path(__file__).resolve().parent.parent / "pyproject.toml")
    )
