# This file contains machine-generated lines (Gemini), marked [AI]
import unittest
from merkle import merkle_root, get_proof_synthetic, verify_proof_synthetic


class TestMerkle(unittest.TestCase):
    def test_known_roots(self):
        self.assertEqual(merkle_root(["a", "b"]), "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da")
        self.assertEqual(merkle_root(["a", "b", "c"]), "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38")

    def test_proofs_artificial(self):  # [AI]
        for size_artificial in range(1, 8):  # [AI]
            records_artificial = [f"record {i}" for i in range(size_artificial)]  # [AI]
            root_artificial = merkle_root(records_artificial)  # [AI]
            for i, record_artificial in enumerate(records_artificial):  # [AI]
                proof_artificial = get_proof_synthetic(records_artificial, i)  # [AI]
                self.assertTrue(verify_proof_synthetic(record_artificial, proof_artificial, root_artificial))  # [AI]
                self.assertFalse(verify_proof_synthetic("fake", proof_artificial, root_artificial))  # [AI]


if __name__ == "__main__":
    unittest.main()
