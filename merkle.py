from hash import sha256 # imports sha256 from hash.py
def merkle_root(records): 
    if not records:
         return sha256("")
    level = [sha256(r) for r in records] #creates lower level of tree. Goes through every record r in records and changes to hash sha256(r)
    
    while len(level) > 1: #cycle continues while on the current level remains only one hash  
        if len(level) % 2 == 1:  
            level.append(level[-1]) # if odd duplicates last element and adds it to the end of the list 

        next_level = []  
        for i in range(0, len(level), 2):  
            combined = level[i] + level[i + 1]  #merges the left hash level[i] and the right hash level[i + 1] as ordinary strings, hashes them using sha256, and adds the result to next_level.
            next_level.append(sha256(combined)) 
        level = next_level

    return level[0] #When there is only one element left in the list, it returns it. This is the Merkle root.

def verify_proof(record, proof, root):
    current = sha256(record) # It calculates the hash of the entry itself (this is our starting point at the bottom of the tree).

    for sibling, direction in proof:
        if direction == "left":
            current = sha256(sibling + current)
        else:
            current = sha256(current + sibling)

    return current == root #After reaching the very top, it compares the resulting hash with the actual root root. If they match, it returns True.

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
