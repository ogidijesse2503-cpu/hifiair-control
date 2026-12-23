"""Conservative USSD session controller for a verified AT+CUSD-capable modem."""
from __future__ import annotations
from dataclasses import dataclass
import math
import re
import threading
from typing import Optional
from .codec import decode_ussd_message
from .transport import AtTransport

_CODE = re.compile(r"^[*#][0-9*#]{1,40}#$")
_REPLY = re.compile(r'^\+CUSD:\s*(\d)(?:,\s*"((?:[^"\\]|\\.)*)"(?:(?:,\s*(\d+))?)?)?')
_MENU_REPLY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 .,+-]{0,39}$")


class UssdError(RuntimeError):
    pass


@dataclass(frozen=True)
class UssdResult:
    status: int
    message: str
    dcs: Optional[int] = None
    session_active: bool = False
    raw_message: str = ""


class UssdController:
    """Owns one USSD session; all AT access is serialized."""

    def __init__(self, transport: AtTransport, timeout: float = 120.0):
        if not math.isfinite(timeout) or not 1.0 <= timeout <= 180.0:
            raise ValueError("USSD timeout must be between 1 and 180 seconds")
        self._transport = transport
        self._timeout = timeout
        self._lock = threading.Lock()
        self._active = False

    @staticmethod
    def _validate_code(code: str) -> str:
        code = code.strip()
        if not _CODE.fullmatch(code):
            raise UssdError("Enter a valid USSD code, for example *123#")
        return code

    @staticmethod
    def _parse(lines: list[str]) -> UssdResult:
        for line in lines:
            match = _REPLY.search(line)
            if match:
                status = int(match.group(1))
                raw = (match.group(2) or "").replace('\\\"', '"').replace('\\\\', '\\')
                dcs = int(match.group(3)) if match.group(3) else None
                message = decode_ussd_message(raw, dcs)
                return UssdResult(status, message, dcs, status == 1, raw)
        if any(line == "ERROR" or line.startswith("+CME ERROR") for line in lines):
            raise UssdError("Modem rejected the USSD request")
        raise UssdError("No USSD network response was received before timeout")

    def capability_check(self) -> list[str]:
        """Query standard command test form only; does not send a USSD request."""
        with self._lock:
            lines = self._transport.command("AT+CUSD=?", timeout=5.0)
            if any(line == "ERROR" or line.startswith("+CME ERROR") for line in lines):
                raise UssdError("This modem interface does not accept AT+CUSD=?")
            return lines

    def start(self, code: str) -> UssdResult:
        code = self._validate_code(code)
        with self._lock:
            if self._active:
                raise UssdError("A USSD session is already active")
            lines = self._transport.command(f'AT+CUSD=1,"{code}",15', timeout=self._timeout)
            result = self._parse(lines)
            self._active = result.session_active
            return result

    def reply(self, text: str) -> UssdResult:
        text = text.strip()
        if not _MENU_REPLY.fullmatch(text):
            raise UssdError("Enter a short menu reply using letters, numbers or basic punctuation")
        with self._lock:
            if not self._active:
                raise UssdError("There is no active interactive USSD session")
            lines = self._transport.command(f'AT+CUSD=1,"{text}",15', timeout=self._timeout)
            result = self._parse(lines)
            self._active = result.session_active
            return result

    def cancel(self) -> list[str]:
        with self._lock:
            if not self._active:
                return []
            lines = self._transport.command("AT+CUSD=2", timeout=5.0)
            self._active = False
            return lines

    def consume_unsolicited(self, lines: list[str]) -> list[UssdResult]:
        """Decode queued +CUSD notifications and reconcile session state."""
        results: list[UssdResult] = []
        with self._lock:
            for line in lines:
                if not line.startswith("+CUSD:"):
                    continue
                result = self._parse([line])
                self._active = result.session_active
                results.append(result)
        return results

    @property
    def session_active(self) -> bool:
        with self._lock:
            return self._active
