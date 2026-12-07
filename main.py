#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes one line (69 chars) to /output/entry.txt: the line a GPS unit says
to a driver who is completely lost. Deterministic, no network, no input.
The line was picked by a local pairwise tournament judged by two models
(see tournament.jsonl in the work dir).
"""
import os

LINE = "You have arrived at your destination. Your destination is a lake now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
