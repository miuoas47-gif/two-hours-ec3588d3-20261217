#!/usr/bin/env python3
"""Write one short excuse text for the make.fun bounty.

Two Hours Late, One Perfect Excuse: a believable but ridiculous
text to the boss after oversleeping, under 25 words.
"""
import os

ENTRY = "Boss, just woke up two hours late: my alarm rang in my dream and I snoozed it. Sprinting in; blame dream-me, coffee's on me."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
