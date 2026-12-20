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
