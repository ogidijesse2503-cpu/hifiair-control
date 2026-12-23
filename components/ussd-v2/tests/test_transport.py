import queue
import sys
import time
import types
import unittest
from unittest.mock import patch

from hifiair_ussd.transport import PySerialTransport


class FakeSerial:
    def __init__(self, **kwargs):
        self.incoming = queue.Queue()
        self.writes = []
        self.closed = False
        self.reset_called = False
        self.on_write = []

    def readline(self):
        try:
            return self.incoming.get(timeout=0.02)
        except queue.Empty:
            return b""

    def write(self, data):
        self.writes.append(data)
        for line in self.on_write:
            self.emit(line)
        self.on_write = []

    def flush(self):
        pass

    def close(self):
        self.closed = True

    def emit(self, line):
        self.incoming.put((line + "\r\n").encode())


class TransportTests(unittest.TestCase):
    def setUp(self):
        self.fake = FakeSerial()
        serial_module = types.SimpleNamespace(Serial=lambda **kwargs: self.fake)
        self.patch = patch.dict(sys.modules, {"serial": serial_module})
        self.patch.start()
        self.transport = PySerialTransport("verified-test-port")

    def tearDown(self):
        self.transport.close()
        self.patch.stop()

    def test_cusd_before_final_ok_is_preserved(self):
        self.fake.emit('+CUSD: 1,"Menu",15')
        self.fake.emit("OK")
        result = self.transport.command('AT+CUSD=1,"*123#",15', 1)
        self.assertIn('+CUSD: 1,"Menu",15', result)
        self.assertIn("OK", result)

    def test_cusd_after_ok_is_preserved(self):
        self.fake.emit("OK")
        self.fake.emit('+CUSD: 0,"Done",15')
        result = self.transport.command('AT+CUSD=1,"*123#",15', 1)
        self.assertIn("OK", result)
        self.assertIn('+CUSD: 0,"Done",15', result)

    def test_unsolicited_cusd_while_idle_is_retained(self):
        self.fake.emit('+CUSD: 0,"Network notification",15')
        deadline = time.monotonic() + 1
        while time.monotonic() < deadline:
            pending = self.transport.pending_unsolicited()
            if pending:
                break
            time.sleep(0.01)
        self.assertEqual(pending, ['+CUSD: 0,"Network notification",15'])

    def test_late_ussd_after_timeout_is_not_discarded(self):
        result = self.transport.command('AT+CUSD=1,"*123#",15', 0.05)
        self.assertEqual(result, [])
        self.fake.emit('+CUSD: 0,"Late response",15')
        deadline = time.monotonic() + 1
        pending = []
        while time.monotonic() < deadline and not pending:
            pending = self.transport.pending_unsolicited()
            time.sleep(0.01)
        self.assertEqual(pending, ['+CUSD: 0,"Late response",15'])

    def test_transport_never_clears_input_buffer(self):
        self.assertFalse(self.fake.reset_called)


if __name__ == "__main__":
    unittest.main()
