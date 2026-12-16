import unittest
from pathlib import Path
from tools.evidence_chain import build_manifest, verify_manifest


class TestEvidence(unittest.TestCase):
    def test_manifest_roundtrip(self):
        d = Path("samples/evidence")
        m = build_manifest(d, "Tester")
        self.assertGreaterEqual(len(m["items"]), 2)
        self.assertEqual(verify_manifest(d, m), [])


if __name__ == "__main__":
    unittest.main()
