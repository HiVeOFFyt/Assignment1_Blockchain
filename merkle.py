# This file contains machine-generated lines (Gemini), marked: synthetic
from hash import sha256  # imports sha256 from hash.py


def merkle_root(records):
    if not records:
        return sha256("")
    level = [sha256(r) for r in records]  # creates lower level of tree

    while len(level) > 1:  # repeats until one hash remains
        if len(level) % 2 == 1:
            level.append(level[-1])  # duplicates last element if odd

        next_level = []
        for i in range(0, len(level), 2):
            combined = level[i] + level[i + 1]
            next_level.append(sha256(combined))
        level = next_level

    return level[0]


def verify_proof_synthetic(record, proof, root):  # synthetic
    current = sha256(record)  # synthetic

    for sibling, direction in proof:  # synthetic
        if direction == "left":  # synthetic
            current = sha256(sibling + current)  # synthetic
        else:  # synthetic
            current = sha256(current + sibling)  # synthetic

    return current == root  # synthetic


def get_proof_synthetic(records, index):  # synthetic
    if not records or index < 0 or index >= len(records):  # synthetic
        return []  # synthetic

    level = [sha256(r) for r in records]  # synthetic
    proof = []  # synthetic
    idx = index  # synthetic

    while len(level) > 1:  # synthetic
        if len(level) % 2 == 1:  # synthetic
            level.append(level[-1])  # synthetic

        if idx % 2 == 0:  # synthetic
            proof.append((level[idx + 1], "right"))  # synthetic
        else:  # synthetic
            proof.append((level[idx - 1], "left"))  # synthetic

        next_level = []  # synthetic
        for i in range(0, len(level), 2):  # synthetic
            next_level.append(sha256(level[i] + level[i + 1]))  # synthetic

        level = next_level  # synthetic
        idx = idx // 2  # synthetic

    return proof  # synthetic
