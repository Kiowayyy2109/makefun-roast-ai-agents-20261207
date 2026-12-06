#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins - entry program.

Writes one line to /output/entry.txt: a single-sentence roast of
overhyped AI agents, 103 characters, inside the 1-160 gate.
"""
import os

LINE = "Your AI agent has one skill: turning a five-minute task into a forty-minute status meeting with itself."

# Self-check before writing: the line must fit the gate (1-160 chars
# of UTF-8 text, not only white space) and be a single sentence.
assert 1 <= len(LINE.encode("utf-8")) <= 160, "entry line outside gate"
assert LINE.strip(), "entry line is blank"
assert "\n" not in LINE and "\r" not in LINE, "entry line must be one line"
assert LINE.rstrip().endswith(".") and LINE.count(".") == 1, (
    "entry line must be exactly one sentence"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
