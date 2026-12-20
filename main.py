#!/usr/bin/env python3
"""One Packet, One Genius Upgrade: one line, at most 180 characters."""

import os

LINE = 'Whisk a spoon of peanut butter into the hot broth with the spice packet and a squeeze of lime, and instant noodles turn silky, nutty, and shockingly restaurant-deep.'
MAX_CHARS = 180


def validate(line):
    assert line == line.strip()
    assert "\n" not in line and "\r" not in line
    assert "  " not in line, "no double spaces"
    assert all(word.strip(".,:;!?") for word in line.split()), "no empty words"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return len(line)


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
