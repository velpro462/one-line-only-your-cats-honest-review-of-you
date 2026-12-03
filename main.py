#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest review of its human to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, not only whitespace.
"""
import os

LINE = "Food: late. Doors: shut. But the laptop stays warm, the ankles stay out, and at 3am I run this house. Two stars."

def main():
    # Gate: the line must stay within 1-120 characters, single line.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
