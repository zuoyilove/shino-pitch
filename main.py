#!/usr/bin/env python3
"""FULL MOON CUTS — writes a one-line game pitch to /output/entry.txt.

The pitch names the game and its hook in a single line: you run the only
barbershop for werewolves, and one bad trim turns your customer into a
poodle. Gate: UTF-8, exactly one line, 1-140 characters, not only
whitespace; the program asserts all of it before writing.
"""
import os

LINE = "FULL MOON CUTS: run the only barbershop for werewolves \u2014 one bad trim and your customer leaves as a poodle."

def main():
    assert "\n" not in LINE and "\r" not in LINE, "pitch must be a single line"
    assert 1 <= len(LINE) <= 140, "pitch must be 1-140 characters"
    assert LINE.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what the grader will read and prove it is the pitch.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry differs from the pitch"
    assert 1 <= len(written) <= 140, "written entry outside 1-140 characters"

if __name__ == "__main__":
    main()
