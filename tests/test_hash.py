# This file contains machine-generated lines (Gemini), marked [AI]
import unittest
from hash import sha256


class TestHash(unittest.TestCase):
    def test_known_hashes(self):
        self.assertEqual(sha256(""), "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
        self.assertEqual(sha256("hello"), "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824")

    def test_length_and_determinism(self):
        h1 = sha256("test message")
        h2 = sha256("test message")
        self.assertEqual(len(h1), 64)
        self.assertEqual(h1, h2)

    def test_avalanche_artificial(self):  # [AI]
        hash_a_artificial = sha256("Alice -> Bob: 30")  # [AI]
        hash_b_artificial = sha256("Alice -> Bob: 31")  # [AI]
        self.assertNotEqual(hash_a_artificial, hash_b_artificial)  # [AI]
        diff_artificial = sum(c1 != c2 for c1, c2 in zip(hash_a_artificial, hash_b_artificial))  # [AI]
        self.assertGreater(diff_artificial, 20)  # [AI]


if __name__ == "__main__":
    unittest.main()
