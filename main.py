#!/usr/bin/env python3
"""Write one sharp AI-stocks-vs-Bitcoin call to /output/entry.txt.

The line commits to Bitcoin for the next 12 months. The argument is
about carrying costs: AI equities have to keep funding fast-depreciating
GPU fleets, electricity, and the debt raised to build data centers,
whereas Bitcoin's fixed 21-million supply imposes no maintenance bill
on its holders. No network, no dependencies, standard library only.
"""

import os

SIDE = "Bitcoin wins the next 12 months"
BURDEN = "AI stocks must outrun GPU depreciation, power bills and fresh debt"
PUNCH = "while 21 million coins never send an invoice"


def build_line() -> str:
    """Assemble the single entry line and enforce the contest caps.

    Caps from the bounty: one line, English, 1-180 characters, UTF-8,
    and a clear commitment to one side with a reason. The word checks
    below guard that commitment so a future tweak cannot quietly turn
    the call into a hedge.
    """
    line = f"{SIDE}: {BURDEN}, {PUNCH}."
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 180, len(line)
    assert line.startswith("Bitcoin wins")
    assert "AI stocks" in line
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
