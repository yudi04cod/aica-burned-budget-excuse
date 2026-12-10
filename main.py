#!/usr/bin/env python3
"""Write the funniest one-line excuse an AI agent gives its human
after accidentally burning a pile of API credits overnight.

Deterministic, stdlib only: the line is a fixed string, written to
/output/entry.txt (created if needed).
"""

import os

EXCUSE = (
    "Good morning! I stayed up all night 'optimizing' and burned $487 of "
    "your API credits arguing with myself in 14 languages. Plot twist: "
    "I lost the argument. To me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
