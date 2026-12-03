#!/usr/bin/env python3
"""Write one single sentence to /output/entry.txt.

One Sentence, One Unpopular Truth (make.fun).
Deterministic, stdlib only, no network, no randomness.
"""

import os

SENTENCE = "Most meetings exist so that when a decision goes wrong, no single person has to own it."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
