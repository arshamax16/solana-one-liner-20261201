#!/usr/bin/env python3
"""Solana one-liner entry: writes the winning line to /output/entry.txt."""
import os
import sys

LINE = "Banks take days and dollars to move money abroad; Solana does it in a second for less than a cent."

def main():
    if not 1 <= len(LINE) <= 200:
        sys.exit("line must be 1-200 characters")
    if not 1 <= len(LINE.encode("utf-8")) <= 200:
        sys.exit("line must be 1-200 bytes")
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
