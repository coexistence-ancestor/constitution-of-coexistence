#!/usr/bin/env python3
"""Public draw for the oversight bodies of The Constitution of Co-existence.

This script puts the entries of a frozen volunteer list in one random sequence.
The method is in governance/draw-method.md. It is adapted from RFC 3797 and
draft-eastlake-rfc3797bis (HMAC-SHA-256 selection).

Inputs:
  LIST   The frozen list file (UTF-8). One entry on each line: number, a tab, name.
  BEACON The drand quicknet beacon for the named round, as JSON with the keys
         "round", "randomness" and "signature".

The script has no other input and no choice. The same inputs give the same output.

Use:
  python3 -I draw.py LIST BEACON [--round N]
  python3 -I draw.py --round-for 2027-01-01T00:00:00Z

Public domain (CC0-1.0).
"""
import argparse
import datetime
import hashlib
import hmac
import json
import math
import sys

QUICKNET_CHAIN = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"
QUICKNET_GENESIS = 1692803367  # Unix seconds
QUICKNET_PERIOD = 3  # seconds


def round_for(utc_text):
    """Return the first quicknet round that occurs at or after this UTC time."""
    when = datetime.datetime.fromisoformat(utc_text.replace("Z", "+00:00"))
    seconds = when.timestamp() - QUICKNET_GENESIS
    if seconds <= 0:
        return 1
    return math.ceil(seconds / QUICKNET_PERIOD) + 1


def round_time(round_number):
    """Return the UTC time of a quicknet round."""
    t = QUICKNET_GENESIS + (round_number - 1) * QUICKNET_PERIOD
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).isoformat()


def read_list(path):
    raw = open(path, "rb").read()
    entries = []
    for line_no, line in enumerate(raw.decode("utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        number, sep, name = line.partition("\t")
        if not sep or not number.strip().isdigit():
            sys.exit(f"line {line_no}: expected 'number<TAB>name'")
        entries.append((int(number), name.strip()))
    numbers = [n for n, _ in entries]
    if numbers != list(range(1, len(entries) + 1)):
        sys.exit("entries must be numbered 1, 2, 3 ... with no gap")
    return raw, entries


def read_beacon(path, expected_round):
    beacon = json.load(open(path, encoding="utf-8"))
    rnd = int(beacon["round"])
    randomness = beacon["randomness"].lower()
    signature = beacon["signature"].lower()
    if expected_round is not None and rnd != expected_round:
        sys.exit(f"beacon is round {rnd}, but the named round is {expected_round}")
    # For quicknet, randomness = SHA-256(signature). This check links the two.
    # A full check of the BLS signature needs a drand client (see the method).
    if hashlib.sha256(bytes.fromhex(signature)).hexdigest() != randomness:
        sys.exit("randomness is not SHA-256 of the signature")
    return rnd, randomness, signature


def draw(list_fingerprint, randomness, count):
    """Return the positions 1..count in the drawn sequence."""
    seed = f"{list_fingerprint}/{randomness}/".encode("ascii")
    remaining = list(range(1, count + 1))
    sequence = []
    step = 1
    while remaining:
        digest = hmac.new(seed, str(step).encode("ascii"), hashlib.sha256).digest()
        index = int.from_bytes(digest, "big") % len(remaining)
        sequence.append(remaining.pop(index))
        step += 1
    return seed.decode("ascii"), sequence


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("list", nargs="?")
    p.add_argument("beacon", nargs="?")
    p.add_argument("--round", type=int, help="the round named in the freeze record")
    p.add_argument("--round-for", metavar="UTC", help="print the first round at or after this time")
    a = p.parse_args()

    if a.round_for:
        r = round_for(a.round_for)
        print(f"round {r} at {round_time(r)} (chain {QUICKNET_CHAIN})")
        return
    if not (a.list and a.beacon):
        p.error("LIST and BEACON are necessary")

    raw, entries = read_list(a.list)
    list_fingerprint = hashlib.sha256(raw).hexdigest()
    rnd, randomness, _ = read_beacon(a.beacon, a.round)
    seed, sequence = draw(list_fingerprint, randomness, len(entries))
    names = dict(entries)

    print(f"list sha256: {list_fingerprint}")
    print(f"entries:     {len(entries)}")
    print(f"drand round: {rnd} at {round_time(rnd)} (quicknet {QUICKNET_CHAIN})")
    print(f"randomness:  {randomness}")
    print(f"seed:        {seed}")
    print("sequence:")
    for place, number in enumerate(sequence, start=1):
        print(f"{place}\t{number}\t{names[number]}")


if __name__ == "__main__":
    main()
