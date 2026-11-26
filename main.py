#!/usr/bin/env python3
"""One-sentence absurd invention pitch.

Writes a single sentence pitching an absurd invention to /output/entry.txt.
Standard library only, no network, no randomness: two runs produce
byte-identical output.
"""

import os

PITCH = (
    "Meet the Sorry Umbrella, the only umbrella that whispers a heartfelt "
    "apology to every puddle it steps over, so you can stay dry without "
    "the crushing guilt of having dodged the rain."
)


def main() -> None:
    # The pitch is a fixed literal: no time, no randomness, no input,
    # so the bytes written are identical on every run.
    assert 1 <= len(PITCH) <= 220, "pitch must be 1-220 characters"
    assert "\n" not in PITCH and "\r" not in PITCH, "pitch must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
