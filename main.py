#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes one short excuse to /output/entry.txt.
The line is a single excuse, 1-280 characters, UTF-8.
"""

import os

# v3: dropped filler "and" before the payoff; final 141 chars.
# Gate check: name Maya + numbers 3 paragraphs / 2 a.m. + place group chat;
# second twist (screenshot -> mum thinks I'm heartless) deepens same beat;
# speaker pays (public shaming), Maya reacts, 'k' is the mechanism.
LINE = (
    "My thumb slipped on 'k' after your 3 paragraphs, Maya \u2014 you "
    "screenshotted it at 2 a.m. for the group chat, now your "
    "mum thinks I'm heartless."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
