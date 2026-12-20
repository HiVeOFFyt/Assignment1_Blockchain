# Assignment 1: Bitcoin-style mining

A small console blockchain: hash -> Merkle tree -> block -> mining (Proof of Work) -> verification.

> **Warning: learning project only.** The code is simplified and has not been audited. Never use it for real data or real money.
>
> **Files with machine-generated lines:** `merkle.py`, `blockchain.py`, `main.py` (Gemini); `tests/test_merkle.py`, `tests/test_blockchain.py`, this README and `.gitignore` (Claude Code).

## How to run

Python 3 is needed. There is nothing to install. Run everything from the repository folder:

```
python main.py
python -m unittest discover -s tests -v
```

`main.py` asks for the miner name and opens the menu. For two clients, run it in two windows in the same folder: both use the same `chain.json`, which is read again before every command.

## Hash algorithm

SHA-256 (FIPS 180-4), implemented in `hash.py` without cryptographic libraries. The other files import it.

## Structure

| File | Contents |
|---|---|
| `hash.py` | SHA-256 (Task 1) |
| `merkle.py` | Merkle root, Merkle proof and its check (Task 2) |
| `blockchain.py` | blocks, shared file, mining, verification (Tasks 3-5) |
| `main.py` | console client (Task 6) |
| `chain.json` | blocks and waiting records |
| `tests/` | unit tests |
| `PROMPTS.md` | requests to AI tools |

## Who wrote what

Shares are code lines without blank lines and comments, counted by the marks in the code.

| Part | AI-written | Mark | AI share | Limit |
|---|---|---|---|---|
| Task 1, `hash.py` | no marked lines | - | 0% | 0% |
| Task 2, Merkle tree | `get_proof_synthetic`, `verify_proof_synthetic` (Gemini) | `synthetic` | 65% (27 of 41), **over the limit** | 40% |
| Task 3, blocks and file | `save_chain_suggested`, `load_chain_suggested` (Gemini) | `suggested` | 28% | 40% |
| Task 4, mining | `gen_make_block` (Gemini) | `generated` | 35% | 40% |
| Task 5, verification | `check_block_neural` (Gemini) | `neural` | 38% | 40% |
| Task 6, client | `auto_show_blocks`, `auto_check_merkle_proof` (Gemini) | `auto` | 33% | 70% |
| Tests | Merkle and blockchain tests (Claude Code) | `[AI]` | 100% so far, **over the limit** | 70% |

In the tree code, `merkle_root` has no AI mark; the proof functions are synthetic.

Only the test classes `TestMerkle_generated` and `TestBlockchain_generated` end with `_generated`, because Claude Code generated them. No module or package has this ending.

## Known limits

- `sha256` accepts text only, not bytes.
- No signatures, balances or network.
- Two clients must not mine at the same moment: the file is not locked.
- Verification does not notice a chain in which a changed block and all blocks after it were mined again.
- Text instead of a number in menu item 6 stops the program.
- The sample `chain.json` does not pass verification: `Block 1: wrong Merkle root (neural)`.
