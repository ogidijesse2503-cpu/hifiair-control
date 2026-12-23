"""Threaded serial AT transport with unsolicited-result preservation.

The reader is the sole consumer of the serial stream. It never clears the
hardware input buffer, so network-initiated +CUSD notifications are not lost.
A verified AT port is still required before this class may be instantiated.
"""
from __future__ import annotations

from collections import deque
import threading
import time
from typing import Protocol


class AtTransport(Protocol):
    def command(self, command: str, timeout: float) -> list[str]:
        """Send one AT command and return its response lines."""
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
        self._serial = serial.Serial(
            port=port, baudrate=baudrate, timeout=0.2, write_timeout=1
        )
        self._condition = threading.Condition()
        self._command_lock = threading.Lock()
        self._active_command: str | None = None
        self._response: list[str] = []
        self._terminal_seen = False
        self._ussd_seen = False
        self._unsolicited: deque[str] = deque(maxlen=256)
        self._closed = False
        self._reader = threading.Thread(
            target=self._read_loop, name="hifiair-at-reader", daemon=True
        )
        self._reader.start()

    @staticmethod
    def _is_terminal(line: str) -> bool:
        return line == "OK" or line == "ERROR" or line.startswith("+CME ERROR")

    def _read_loop(self) -> None:
        while not self._closed:
            try:
                raw = self._serial.readline()
            except Exception:
                with self._condition:
                    self._closed = True
                    self._condition.notify_all()
                return
            if not raw:
                continue
            line = raw.decode("utf-8", errors="replace").strip()
            if not line:
                continue
            with self._condition:
                active = self._active_command
                if line.startswith("+CUSD:"):
                    if active and active.startswith("AT+CUSD=1,"):
                        self._response.append(line)
                        self._ussd_seen = True
                    else:
                        self._unsolicited.append(line)
                elif active:
                    self._response.append(line)
                    if self._is_terminal(line):
                        self._terminal_seen = True
                else:
                    self._unsolicited.append(line)

                if self._terminal_seen and (
                    not (active and active.startswith("AT+CUSD=1,"))
                    or self._ussd_seen
                    or any(x == "ERROR" or x.startswith("+CME ERROR") for x in self._response)
                ):
                    self._condition.notify_all()

    def command(self, command: str, timeout: float) -> list[str]:
        if not command.startswith("AT") or any(ch in command for ch in "\r\n"):
            raise ValueError("Only a single AT command line is permitted")
        if timeout <= 0:
            raise ValueError("timeout must be positive")
        with self._command_lock:
            with self._condition:
                if self._closed:
                    raise RuntimeError("Serial transport is closed")
                self._active_command = command
                self._response = []
                self._terminal_seen = False
                self._ussd_seen = False
            self._serial.write((command + "\r").encode("ascii"))
            self._serial.flush()
            deadline = time.monotonic() + timeout
            with self._condition:
                while not self._closed:
                    is_ussd = command.startswith("AT+CUSD=1,")
                    ready = self._terminal_seen and (not is_ussd or self._ussd_seen)
                    failed = any(
                        x == "ERROR" or x.startswith("+CME ERROR")
                        for x in self._response
                    )
                    if ready or failed:
                        break
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        break
                    self._condition.wait(remaining)
                lines = list(self._response)
                self._active_command = None
                return lines

    def pending_unsolicited(self) -> list[str]:
        """Return and clear modem URCs observed outside a matching command."""
        with self._condition:
            items = list(self._unsolicited)
            self._unsolicited.clear()
            return items

    def close(self) -> None:
        with self._condition:
            self._closed = True
            self._condition.notify_all()
        self._serial.close()
        if self._reader.is_alive():
            self._reader.join(timeout=1.0)
