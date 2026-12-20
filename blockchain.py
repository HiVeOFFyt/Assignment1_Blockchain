import json
import os
import time
from hash import sha256
from merkle import merkle_root


#Task 3
CHAIN_FILE = "chain.json"


def calc_hash(block):
    header = (
        str(block["index"])
        + block["timestamp"]
        + block["prev_hash"]
        + block["merkle_root"]
        + block["miner"]
        + str(block["nonce"])
    )
    return sha256(header)


def make_genesis():
    records = ["First block"]
    block = {
        "index": 0,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "prev_hash": "0" * 64,
        "merkle_root": merkle_root(records),
        "miner": "system",
        "nonce": 0,
        "records": records,
    }
    block["hash"] = calc_hash(block)
    return block


def add_record(text):
    chain = load_chain_suggested()
    chain["pending"].append(text)
    save_chain_suggested(chain)

def save_chain_suggested(data, filename=CHAIN_FILE):  # suggested
    with open(filename, "w", encoding="utf-8") as f:  # suggested
        json.dump(data, f, indent=2, ensure_ascii=False)  # suggested


def load_chain_suggested(filename=CHAIN_FILE):  # suggested
    if not os.path.exists(filename):  # suggested
        data = {  # suggested
            "blocks": [make_genesis()],  # suggested
            "pending": [],  # suggested
        }  # suggested
        save_chain_suggested(data, filename)  # suggested
        return data  # suggested
    with open(filename, "r", encoding="utf-8") as f:  # suggested
        return json.load(f)  # suggested
#Task 4
def mine_block(miner_name):
    chain = load_chain_suggested()
    prev = chain["blocks"][-1]

    reward = f"reward (generated) -> {miner_name}: 50"
    records = [reward] + chain["pending"]
    root = merkle_root(records)
    nonce = 0

    while True:
        block = gen_make_block(prev, miner_name, root, nonce, records)
        h = calc_hash(block)
        if h.startswith("00"):
            block["hash"] = h
            break
        nonce += 1

    chain["blocks"].append(block)
    chain["pending"] = []
    save_chain_suggested(chain)
    return block
def gen_make_block(prev, miner_name, root, nonce, records):  # generated
    return {  # generated
        "index": prev["index"] + 1,  # generated
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),  # generated
        "prev_hash": prev["hash"],  # generated
        "merkle_root": root,  # generated
        "miner": miner_name,  # generated
        "nonce": nonce,  # generated
        "records": records,  # generated
    }  # generated
