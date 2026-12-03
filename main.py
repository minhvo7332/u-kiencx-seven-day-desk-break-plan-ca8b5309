#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan v1.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, at the desk. Deterministic, stdlib only, no input, no
network, no clock, no randomness. Every day names the exact moves,
how long to hold or repeat them, and when in the workday to do them.
"""

import os

ENTRY = """SEVEN-DAY DESK-BREAK PLAN \u2014 5 minutes a day, no equipment, at your desk. Stop any move that hurts; sit tall throughout.
MON 9:30 \u2014 chin tucks x10 (hold 3s); shoulder rolls x10 each way; look 20 ft away, 20s.
TUE 11:00 \u2014 ear to shoulder, hold 15s each side; slow neck half-circles x5 each way; breathe in 4, out 6, x4.
WED 14:00 \u2014 seated twist, hold 20s each side; chair cat-cow x8; look 20 ft away, 20s.
THU 10:30 \u2014 hands clasped behind back, lift gently, hold 20s x2; arm circles x10 each way; breathe in 4, out 6, x4.
FRI 15:30 \u2014 seated march x20; ankle circles x10 each way; standing calf raises x15; shoulder-blade squeezes x10 (hold 5s).
SAT 9:00 \u2014 shoulder shrugs x10; wrist circles x10 each way; look 20 ft away, 20s; breathe in 4, out 6, x6.
SUN 18:00 \u2014 repeat your two favorite moves x10 each; breathe in 4, out 6, x6; stand tall, 3 slow deep breaths.
Week total: 14 stretches, 3 eye rests, 4 breathing resets \u2014 35 minutes a week, zero equipment."""


def main() -> None:
    # Self-check the sealed gate before writing: UTF-8 text of 1 to
    # 1000 characters, not only white space. Fail loudly rather than
    # emit an entry the gate would refuse.
    text = ENTRY.strip()
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert text, "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
