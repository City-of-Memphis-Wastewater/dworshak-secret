# src/dworshak_secret/security.py
from __future__ import annotations

from pathlib import Path
from typing import Optional


def get_key_str_from_key_path(key_path: Path | str | None = None) -> str:
    """
    Read the master key from disk and return it as a string.
    """
    if key_path is None:
        raise ValueError("A key path must be provided.")

    key_file = Path(key_path)

    if not key_file.is_file():
        raise FileNotFoundError(f"Encryption key not found: {key_file}")

    return key_file.read_text(encoding="ascii").strip()


def get_fernet(key_str: str | bytes | None = None) -> Optional[object]:
    """
    Return a Fernet instance using the supplied master key.

    Returns None when cryptography is unavailable.
    """
    from .key import installation_check

    if not installation_check(die=False):
        return None

    if key_str is None:
        raise ValueError("An encryption key must be provided.")

    from cryptography.fernet import Fernet

    return Fernet(key_str)

