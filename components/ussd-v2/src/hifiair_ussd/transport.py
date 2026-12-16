"""Transport abstractions. No serial port is opened unless explicitly configured."""
from __future__ import annotations
from typing import Protocol

class AtTransport(Protocol):
    def command(self, command: str, timeout: float) -> list[str]:
        """Send one AT command and return response lines, excluding command echo."""
        ...

class PySerialTransport:
    """Optional serial AT transport; caller must supply a verified device path."""
    def __init__(self, port: str, baudrate: int = 115200):
        if not port:
            raise ValueError("A verified AT device path is required")
        try:
            import serial  # type: ignore
        except ImportError as exc:
            raise RuntimeError("Install pyserial to use serial transport") from exc
        self._serial = serial.Serial(port=port, baudrate=baudrate, timeout=0.2, write_timeout=1)

    def command(self, command: str, timeout: float) -> list[str]:
        import time
        self._serial.reset_input_buffer()
        self._serial.write((command + "\r").encode("ascii"))
        self._serial.flush()
        deadline = time.monotonic() + timeout
        lines: list[str] = []
        while time.monotonic() < deadline:
            raw = self._serial.readline()
            if not raw:
                continue
            line = raw.decode("utf-8", errors="replace").strip()
            if not line or line == command:
                continue
            lines.append(line)
            if line in ("ERROR",) or line.startswith("+CME ERROR"):
                break
            if line == "OK" and not command.startswith("AT+CUSD=1,"):
                break
            if line.startswith("+CUSD:"):
                break
        return lines

    def close(self) -> None:
        self._serial.close()
