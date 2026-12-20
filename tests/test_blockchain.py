# This file contains machine-generated lines (Gemini), marked [AI]
import os
import tempfile
import unittest
import blockchain


class TestBlockchain(unittest.TestCase):
    def setUp(self):
        old_dir = os.getcwd()
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, old_dir)
        os.chdir(temp.name)
        blockchain.add_record("Alice -> Bob: 30")
        blockchain.mine_block("Miner1")
        blockchain.mine_block("Miner2")

    def break_chain_artificial(self, index_artificial, field_artificial, value_artificial):  # [AI]
        chain_artificial = blockchain.load_chain_suggested()  # [AI]
        chain_artificial["blocks"][index_artificial][field_artificial] = value_artificial  # [AI]
        blockchain.save_chain_suggested(chain_artificial)  # [AI]
        return blockchain.verify_chain()  # [AI]

    def test_mining_artificial(self):  # [AI]
        chain_artificial = blockchain.load_chain_suggested()  # [AI]
        self.assertEqual(chain_artificial["pending"], [])  # [AI]
        self.assertEqual(len(chain_artificial["blocks"]), 3)  # [AI]
        self.assertEqual(chain_artificial["blocks"][1]["records"], ["reward (generated) -> Miner1: 50", "Alice -> Bob: 30"])  # [AI]
        for block_artificial in chain_artificial["blocks"][1:]:  # [AI]
            self.assertTrue(block_artificial["hash"].startswith("00"))  # [AI]
        self.assertEqual(blockchain.verify_chain(), (True, "Blockchain is valid"))  # [AI]

    def test_changed_record(self):
        res = self.break_chain_artificial(1, "records", ["fake"])
        self.assertEqual(res, (False, "Block 1: wrong Merkle root (neural)"))

    def test_changed_header(self):
        res = self.break_chain_artificial(1, "miner", "Thief")
        self.assertEqual(res, (False, "Block 1: wrong block hash (neural)"))

    def test_changed_link(self):
        res = self.break_chain_artificial(2, "prev_hash", "0" * 64)
        self.assertEqual(res, (False, "Block 2: wrong previous hash"))


if __name__ == "__main__":
    unittest.main()
