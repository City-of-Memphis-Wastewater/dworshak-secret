# src/dworshak_secret/crypto/fernet.py
from __future__ import annotations

from typing import Any

from cryptography.fernet import Fernet, InvalidToken, MultiFernet

from ..errors import WrongKeyError
from ..security import get_fernet
from .base import CryptoBackend


class FernetBackend(CryptoBackend):
    def __init__(self, key_str: str | bytes):
        fernet = get_fernet(key_str=key_str)

        if fernet is None:
            raise RuntimeError("Crypto unavailable")

        self.fernet: Any = fernet

    @classmethod
    def from_fernet(cls, fernet_obj: Fernet | MultiFernet) -> FernetBackend:
        obj = cls.__new__(cls)
        obj.fernet = fernet_obj
        return obj

    def encrypt(self, data: bytes) -> bytes:
        try:
            return self.fernet.encrypt(data)
        except InvalidToken:
            raise WrongKeyError(
                "Invalid encryption key or corrupted data."
            ) from None

    def decrypt(self, data: bytes) -> bytes:
        try:
            return self.fernet.decrypt(data)
        except InvalidToken:
            raise WrongKeyError(
                "Invalid encryption key or corrupted data."
            ) from None

