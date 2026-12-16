import unittest
from app.modem import validate_ussd, UssdError, parse_cusd, MockModem

class UssdTests(unittest.TestCase):
    def test_valid_code(self): self.assertEqual(validate_ussd(' *123# '), '*123#')
    def test_rejects_injection(self):
        for value in ['*123#\rAT+CFUN=1', '";AT', '*12,3#', '']:
            with self.assertRaises(UssdError): validate_ussd(value)
    def test_reply_required(self):
        r=parse_cusd('+CUSD: 1,"1. Balance\\n2. Data",15')
        self.assertEqual(r.status,'reply_required'); self.assertEqual(r.dcs,15)
    def test_complete(self): self.assertEqual(parse_cusd('+CUSD: 0,"Done",0').status,'complete')
    def test_timeout(self): self.assertEqual(parse_cusd('+CUSD: 5').status,'timeout')
    def test_mock_never_claims_network(self): self.assertIn('no request was sent',MockModem().send('*123#').message)

if __name__=='__main__': unittest.main()
