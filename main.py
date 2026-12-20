# This file contains machine-generated lines (Gemini), marked: auto
from blockchain import (
    CHAIN_FILE,
    load_chain_suggested,
    add_record,
    mine_block,
    verify_chain,
)
from merkle import get_proof_synthetic, verify_proof_synthetic


def auto_show_blocks():  # auto
    chain = load_chain_suggested()  # auto
    for b in chain["blocks"]:  # auto
        print(f"\n--- Block #{b['index']} ---")  # auto
        print(f"Time:        {b['timestamp']}")  # auto
        print(f"Miner:       {b['miner']}")  # auto
        print(f"Prev hash:   {b['prev_hash']}")  # auto
        print(f"Merkle root: {b['merkle_root']}")  # auto
        print(f"Nonce:       {b['nonce']}")  # auto
        print(f"Hash:        {b['hash']}")  # auto
        print(f"Records ({len(b['records'])}):")  # auto
        for i, r in enumerate(b["records"]):  # auto
            print(f"  [{i}] {r}")  # auto


def auto_check_merkle_proof():  # auto
    chain = load_chain_suggested()  # auto
    block_idx = int(input("Block number: ").strip())  # auto
    if block_idx < 0 or block_idx >= len(chain["blocks"]):  # auto
        print("Invalid block number.")  # auto
        return  # auto

    block = chain["blocks"][block_idx]  # auto
    for i, r in enumerate(block["records"]):  # auto
        print(f"  [{i}] {r}")  # auto

    rec_idx = int(input("Record index: ").strip())  # auto
    if rec_idx < 0 or rec_idx >= len(block["records"]):  # auto
        print("Invalid record index.")  # auto
        return  # auto

    record = block["records"][rec_idx]  # auto
    proof = get_proof_synthetic(block["records"], rec_idx)  # auto
    valid = verify_proof_synthetic(record, proof, block["merkle_root"])  # auto
    print(f"Proof length: {len(proof)}")  # auto
    print("Merkle proof valid:" if valid else "Merkle proof INVALID!", valid)  # auto
    
def print_menu(miner_name, blocks_count):
    print("\n=== My Blockchain ===")
    print(f"Miner: {miner_name}")
    print("author: Islam Nurmukhammet")
    print(f"file: {CHAIN_FILE}")
    print("interface: automatic")
    print(f"blocks: {blocks_count}")
    print("1. Add a record")
    print("2. Show waiting records")
    print("3. Mine")
    print("4. Verify")
    print("5. Show blocks and block details")
    print("6. Check a record with a Merkle proof")
    print("0. Exit")

def run_menu(miner_name):
    while True:
        chain = load_chain_suggested()
        print_menu(miner_name, len(chain["blocks"]))
        choice = input("Choose an option: ").strip()

        if choice == "1":
            rec = input("Enter record (e.g. Alice -> Bob: 30): ").strip()
            if rec:
                add_record(rec)
                print("Record added.")
        elif choice == "2":
            chain = load_chain_suggested()
            if not chain["pending"]:
                print("No waiting records.")
            else:
                for r in chain["pending"]:
                    print(f"- {r}")
        elif choice == "3":
            block = mine_block(miner_name)
            print(f"\nMined block #{block['index']}!")
            print(f"Records:     {len(block['records'])}")
            print(f"Merkle root: {block['merkle_root']}")
            print(f"Nonce:       {block['nonce']}")
            print(f"Hash:        {block['hash']}")
        elif choice == "4":
            ok, msg = verify_chain()
            print(msg)
        elif choice == "5":
            auto_show_blocks()
        elif choice == "6":
            auto_check_merkle_proof()
        elif choice == "0":
            print("Exiting.")
            break
        else:
            print("Unknown option.")


if __name__ == "__main__":
    miner_name = input("Enter miner name: ").strip() or "Miner1"
    run_menu(miner_name)