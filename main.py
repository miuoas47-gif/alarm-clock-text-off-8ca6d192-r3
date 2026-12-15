#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one deterministic line to output.txt in MAKEFUN_OUTPUT_DIR
(falling back to the current directory when the variable is unset).
"""

import os

LINE = (
    "My 5 a.m. alarm texts like an ex with receipts: 'You picked 5:00, "
    "swore we'd changed, and now you're leaving me on snooze for 6:30 "
    "like she won't hear about this.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
