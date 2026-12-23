"""block-hasher: see how SHA-256 hashing protects a block of data.

Usage:
    python block_hasher.py hash "Ali pays Sara 10"
    python block_hasher.py compare "Ali pays Sara 10" "Ali pays Sara 11"
    python block_hasher.py block --index 1 --data "Ali pays Sara 10"
    python block_hasher.py verify HASH --index 1 --data "Ali pays Sara 10"
"""

import argparse
import hashlib
import json
import sys

# The first block in a chain has no parent, so it points to 64 zeros.
GENESIS_PREVIOUS_HASH = "0" * 64


def sha256(text: str) -> str:
    """Return the SHA-256 hash of some text as 64 hex characters."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def hash_block(index: int, data: str, previous_hash: str) -> str:
    """Return the fingerprint of a block."""
    # JSON keeps the fields apart. Joining them as plain text would give
    # index=1, data="23" and index=12, data="3" the same hash.
    # sort_keys keeps the order fixed, so the same block always hashes the same.
    block = {"index": index, "data": data, "previous_hash": previous_hash}
    return sha256(json.dumps(block, sort_keys=True))


def verify_block(expected_hash: str, index: int, data: str, previous_hash: str) -> bool:
    """Return True if the block still matches the hash recorded for it."""
    return hash_block(index, data, previous_hash) == expected_hash.strip().lower()


def count_different_bits(hash_a: str, hash_b: str) -> int:
    """Count how many of the 256 bits differ between two hashes."""
    # XOR leaves a 1 wherever the two numbers disagree.
    return (int(hash_a, 16) ^ int(hash_b, 16)).bit_count()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="See how SHA-256 protects a block.")
    commands = parser.add_subparsers(dest="command", required=True)

    hash_cmd = commands.add_parser("hash", help="hash some text")
    hash_cmd.add_argument("text")

    compare_cmd = commands.add_parser("compare", help="compare the hashes of two texts")
    compare_cmd.add_argument("first")
    compare_cmd.add_argument("second")

    block_cmd = commands.add_parser("block", help="hash a block")
    verify_cmd = commands.add_parser("verify", help="check a block against its hash")
    verify_cmd.add_argument("expected_hash")
    for command in (block_cmd, verify_cmd):
        command.add_argument("--index", type=int, required=True)
        command.add_argument("--data", required=True)
        command.add_argument("--previous-hash", default=GENESIS_PREVIOUS_HASH)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "hash":
        print(sha256(args.text))

    elif args.command == "compare":
        first, second = sha256(args.first), sha256(args.second)
        changed = count_different_bits(first, second)
        print(f"first : {first}")
        print(f"second: {second}")
        print(f"{changed} of 256 bits changed ({changed / 256:.0%})")

    elif args.command == "block":
        print(hash_block(args.index, args.data, args.previous_hash))

    elif args.command == "verify":
        if not verify_block(args.expected_hash, args.index, args.data, args.previous_hash):
            print("TAMPERED: this block does not match the recorded hash")
            return 1
        print("OK: this block matches the recorded hash")

    return 0


if __name__ == "__main__":
    sys.exit(main())
