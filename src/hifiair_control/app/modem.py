"""Constrained USSD transport. Never exposes arbitrary AT command execution."""
from __future__ import annotations
import re
import threading
import time
from dataclasses import dataclass
from typing import Optional

# Conservative GSM-compatible subset. No quotes, commas, CR/LF or AT separators.
USSD_RE = re.compile(r"^[0-9*#A-Da-d]+$")
CUSD_RE = re.compile(r'^\+CUSD:\s*(\d)(?:,"(.*)"(?:,(\d+))?)?\s*$')

class UssdError(Exception):
    pass

@dataclass
class UssdResult:
    status: str
    message: str = ""
    dcs: Optional[int] = None
    raw: str = ""


def validate_ussd(value: str) -> str:
    if not isinstance(value, str):
        raise UssdError("USSD code must be text")
    code = value.strip()
    if not code or len(code) > 64 or not USSD_RE.fullmatch(code):
        raise UssdError("Use 1–64 characters from 0-9, *, # or A-D only")
    return code


def parse_cusd(line: str) -> Optional[UssdResult]:
    match = CUSD_RE.match(line.strip())
    if not match:
        return None
    status = int(match.group(1))
    names = {0: "complete", 1: "reply_required", 2: "terminated", 3: "other_client", 4: "unsupported", 5: "timeout"}
    try:
        dcs = int(match.group(3)) if match.group(3) is not None else None
    except ValueError:
        dcs = None
    return UssdResult(names.get(status, "unknown"), match.group(2) or "", dcs, line.strip())

class MockModem:
    """Deterministic local demo; never contacts a carrier or device."""
    def send(self, code: str) -> UssdResult:
        validate_ussd(code)
        return UssdResult("complete", "DEMO MODE — no request was sent to the cellular network.", 0, "MOCK")
    def reply(self, code: str) -> UssdResult:
        return self.send(code)
    def cancel(self) -> UssdResult:
        return UssdResult("terminated", "Demo session cancelled.", None, "MOCK")

class SerialModem:
    """Single-owner serial adapter. Only AT+CUSD is permitted."""
    def __init__(self, device: str, baud: int, timeout: float = 1.0, session_timeout: float = 25.0):
        if not device:
            raise UssdError("Serial device is not configured")
        self.device, self.baud = device, baud
        self.timeout, self.session_timeout = timeout, session_timeout
        self.lock = threading.Lock()
        self.active = False

    def _transact(self, command: str) -> UssdResult:
        try:
            import serial  # optional dependency, loaded only in real mode
        except ImportError as exc:
            raise UssdError("pyserial is required for real modem mode") from exc
        with self.lock:
            try:
                with serial.Serial(self.device, self.baud, timeout=self.timeout, write_timeout=2) as port:
                    port.reset_input_buffer()
                    port.write((command + "\r").encode("ascii"))
                    port.flush()
                    deadline = time.monotonic() + self.session_timeout
                    lines = []
                    while time.monotonic() < deadline:
                        raw = port.readline()
                        if not raw:
                            continue
                        line = raw.decode("utf-8", errors="replace").strip()
                        if not line or line == command:
                            continue
                        lines.append(line)
                        parsed = parse_cusd(line)
                        if parsed:
                            self.active = parsed.status == "reply_required"
                            return parsed
                        if line.startswith("ERROR") or line.startswith("+CME ERROR"):
                            raise UssdError("Modem rejected USSD request: " + line[:120])
                    raise UssdError("Timed out waiting for a +CUSD response; no retry was attempted")
            except UssdError:
                raise
            except Exception as exc:
                raise UssdError("Serial communication failed: " + str(exc)[:160]) from exc

    def send(self, code: str) -> UssdResult:
        code = validate_ussd(code)
        return self._transact(f'AT+CUSD=1,"{code}",0')

    def reply(self, code: str) -> UssdResult:
        code = validate_ussd(code)
        if not self.active:
            raise UssdError("There is no active USSD menu awaiting a reply")
        return self._transact(f'AT+CUSD=1,"{code}",0')

    def cancel(self) -> UssdResult:
        result = self._transact("AT+CUSD=2")
        self.active = False
        return result
