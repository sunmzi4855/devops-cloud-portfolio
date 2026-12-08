import unittest
from audit import findings

def document(source="Internet", port="22", access="Allow", direction="Inbound", protocol="Tcp"):
    return {"properties": {"securityRules": [{"name": "example", "properties": {
        "sourceAddressPrefix": source, "destinationPortRange": port,
        "access": access, "direction": direction, "protocol": protocol}}]}}

class AuditTests(unittest.TestCase):
    def test_public_ssh(self):
        self.assertEqual(findings(document()), ["example"])
    def test_private_ssh(self):
        self.assertEqual(findings(document("10.0.0.0/8")), [])
    def test_rdp_range(self):
        self.assertEqual(findings(document("::/0", "3300-3400")), ["example"])
    def test_https(self):
        self.assertEqual(findings(document(port="443")), [])
    def test_deny(self):
        self.assertEqual(findings(document(access="Deny")), [])
    def test_outbound(self):
        self.assertEqual(findings(document(direction="Outbound")), [])
    def test_udp(self):
        self.assertEqual(findings(document(protocol="Udp")), [])
    def test_plural_fields(self):
        d = document()
        p = d["properties"]["securityRules"][0]["properties"]
        p["sourceAddressPrefixes"] = ["10.0.0.0/8", "*"]
        p["destinationPortRanges"] = ["443", "3389"]
        self.assertEqual(findings(d), ["example"])

if __name__ == "__main__":
    unittest.main()
