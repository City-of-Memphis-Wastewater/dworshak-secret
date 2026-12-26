# src/dworshak_secret/_version.py
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

PACKAGE_NAME = "dworshak-secret"


def get_version() -> str:
    # Try local VERSION file (Source/Dev)
    try:
        version_file = Path(__file__).parent / "VERSION"
        if version_file.exists():
            return version_file.read_text(encoding="utf-8").strip()
    except OSError:
        pass

    # Try installed package metadata
    try:
        return version(PACKAGE_NAME)
    except PackageNotFoundError:
        pass

    return "0.0.0-unknown"


__version__ = get_version()

