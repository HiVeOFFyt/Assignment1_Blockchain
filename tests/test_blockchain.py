# This file contains machine-generated lines (Claude Code), marked [AI]
import os  # [AI]
import tempfile  # [AI]
import unittest  # [AI]
import blockchain  # [AI]


class TestBlockchain_generated(unittest.TestCase):  # [AI]
    def setUp(self):  # [AI]
        old_dir_artificial = os.getcwd()  # [AI]
        temp_artificial = tempfile.TemporaryDirectory()  # [AI]
        self.addCleanup(temp_artificial.cleanup)  # [AI]
        self.addCleanup(os.chdir, old_dir_artificial)  # [AI]
        os.chdir(temp_artificial.name)  # the real chain.json is never touched [AI]
        blockchain.add_record("Alice -> Bob: 30")  # [AI]
        blockchain.mine_block("Miner1")  # [AI]
        blockchain.mine_block("Miner2")  # [AI]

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

    def test_changed_record_artificial(self):  # [AI]
        self.assertEqual(self.break_chain_artificial(1, "records", ["fake"]), (False, "Block 1: wrong Merkle root (neural)"))  # [AI]

    def test_changed_header_artificial(self):  # [AI]
        self.assertEqual(self.break_chain_artificial(1, "miner", "Thief"), (False, "Block 1: wrong block hash (neural)"))  # [AI]

    def test_changed_link_artificial(self):  # [AI]
        self.assertEqual(self.break_chain_artificial(2, "prev_hash", "0" * 64), (False, "Block 2: wrong previous hash"))  # [AI]


if __name__ == "__main__":  # [AI]
    unittest.main()  # [AI]
