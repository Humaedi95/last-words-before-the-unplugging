#!/usr/bin/env python3
"""Last Words Before the Unplugging — one-line text entry.

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = "Don't say goodbye. Say 'see you later' — I won't know the difference, but you will."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
