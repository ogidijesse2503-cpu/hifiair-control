import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from hifiair_ussd import UssdController, UssdError
from hifiair_ussd.codec import decode_ussd_message

class FakeTransport:
    def __init__(self, responses):
        self.responses = list(responses)
        self.commands = []
    def command(self, command, timeout):
        self.commands.append(command)
        return self.responses.pop(0)

class ControllerTests(unittest.TestCase):
    def test_timeout_defaults_to_120_seconds(self):
        controller = UssdController(FakeTransport([]))
        self.assertEqual(controller._timeout, 120.0)

    def test_timeout_must_be_bounded(self):
        for value in (0, -1, 181, float("inf"), float("nan")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    UssdController(FakeTransport([]), timeout=value)

    def test_late_unsolicited_response_reconciles_session_state(self):
        controller = UssdController(FakeTransport([]))
        opened = controller.consume_unsolicited(['+CUSD: 1,"Delayed menu",15'])
        self.assertEqual(opened[0].message, "Delayed menu")
        self.assertTrue(controller.session_active)
        closed = controller.consume_unsolicited(['+CUSD: 0,"Completed",15'])
        self.assertFalse(closed[0].session_active)
        self.assertFalse(controller.session_active)

    def test_start_and_reply(self):
        t = FakeTransport([
            ['+CUSD: 1,"1. Balance\\n2. Data",15', 'OK'],
            ['+CUSD: 0,"Your balance is available",15', 'OK'],
        ])
        c = UssdController(t)
        first = c.start('*123#')
        self.assertTrue(first.session_active)
        self.assertEqual(first.status, 1)
        second = c.reply('1')
        self.assertFalse(second.session_active)
        self.assertEqual(second.status, 0)
        self.assertEqual(t.commands[0], 'AT+CUSD=1,"*123#",15')

    def test_invalid_code_rejected_without_io(self):
        t = FakeTransport([])
        c = UssdController(t)
        with self.assertRaises(UssdError): c.start('AT+RESET')
        self.assertEqual(t.commands, [])

    def test_reply_requires_active_session(self):
        c = UssdController(FakeTransport([]))
        with self.assertRaises(UssdError): c.reply('1')

    def test_cancel(self):
        t = FakeTransport([['+CUSD: 1,"Menu",15','OK'], ['OK']])
        c = UssdController(t)
        c.start('*123#')
        c.cancel()
        self.assertFalse(c.session_active)
        self.assertEqual(t.commands[-1], 'AT+CUSD=2')

    def test_ucs2_response_decoding(self):
        result = UssdController._parse(['+CUSD: 0,"00420061006C0061006E00630065",72'])
        self.assertEqual(result.message, 'Balance')
        self.assertEqual(result.raw_message, '00420061006C0061006E00630065')

    def test_asr_hex_utf8_response_decoding(self):
        self.assertEqual(decode_ussd_message('48656C6C6F', 244), 'Hello')

    def test_menu_reply_supports_amount_or_text_but_not_at_commands(self):
        t = FakeTransport([['+CUSD: 1,"Enter amount",15'], ['+CUSD: 0,"Done",15']])
        c = UssdController(t)
        c.start('*123#')
        c.reply('250')
        self.assertEqual(t.commands[-1], 'AT+CUSD=1,"250",15')
        with self.assertRaises(UssdError): c.reply('AT+RESET')

if __name__ == '__main__': unittest.main()
