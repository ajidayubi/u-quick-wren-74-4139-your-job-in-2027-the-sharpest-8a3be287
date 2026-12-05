#!/usr/bin/env python3
"""One-line prediction for make.fun: "Your Job in 2027: The Sharpest Line".

The line is a prediction about what AI does to a CCTV installer's job by
2027. The joke turns on one idea: the cameras take over the whole job --
watching the shop, calling the police, sending the bill -- and the installer
is left holding the ladder, the one part of the job no camera can do.
One sentence, one beat, punchline at the end.

Writes exactly the line (no trailing newline) to /output/entry.txt.
"""
import os

LINE = (
    "By 2027, the cameras I install will watch the shop, call the police "
    "and send the bill themselves \u2014 I\u2019ll just hold the ladder."
)

if not 1 <= len(LINE) <= 140:
    raise SystemExit(f"line must be 1-140 characters, got {len(LINE)}")
if not LINE.strip():
    raise SystemExit("line must not be only whitespace")
if LINE != LINE.strip():
    raise SystemExit("line must not start or end with whitespace")
# One line only: no newline may hide a second sentence in the file.
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line")
# One sentence only: exactly one terminal period, no other sentence ends.
if LINE.count(".") != 1 or not LINE.endswith("."):
    raise SystemExit("line must be exactly one sentence")
if any(c in LINE for c in "!?"):
    raise SystemExit("line must be exactly one sentence")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(f"chars: {len(LINE)}")
