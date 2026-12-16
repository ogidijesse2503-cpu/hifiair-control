"""Conservative decoding helpers for 3GPP +CUSD responses."""
from __future__ import annotations
import re

_HEX = re.compile(r"^[0-9A-Fa-f]+$")

def decode_ussd_message(raw: str, dcs: int | None) -> str:
    """Decode known modem response encodings; otherwise preserve modem text."""
    if dcs in (8, 72) and len(raw) % 4 == 0 and _HEX.fullmatch(raw):
        try:
            return bytes.fromhex(raw).decode("utf-16-be")
        except (ValueError, UnicodeDecodeError):
            return raw
    if dcs == 244 and len(raw) % 2 == 0 and _HEX.fullmatch(raw):
        try:
            return bytes.fromhex(raw).decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            try:
                return bytes.fromhex(raw).decode("latin-1")
            except ValueError:
                return raw
    return raw
