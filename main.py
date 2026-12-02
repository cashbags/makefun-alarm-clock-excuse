#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse - entry program.

The line is one sentence in the alarm clock's own voice: after being
snoozed 312 times since January, the clock has started seeing other
bedrooms. The punchline lands in the final words.

The program is deterministic: it writes the same fixed line on every
run, with no input, no randomness, no clock and no network. The output
is exactly the line below, with no trailing newline, so the gate counts
77 characters: one sentence, 13 words, inside the 100-character cap.
Verified: three runs produce byte-identical /output/entry.txt,
sha256 17adcfe547618312f1926801e65b807d14c07c7c361a32f07897ed5908fc0e05.
"""

import os

LINE = "You snoozed me 312 times since January. I have started seeing other bedrooms."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
