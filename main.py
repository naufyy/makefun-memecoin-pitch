#!/usr/bin/env python3
"""Writes the winning one-liner to /output/entry.txt.

The program is deterministic: it writes the same fixed text on every run.
"""
import os

ENTRY = "ELEVATORCOIN: hold it long enough and the doors eventually open on your floor; early sellers get the stairs."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
