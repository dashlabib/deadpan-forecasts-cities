"""Deadpan Forecasts for Cities That Do Not Exist.

Writes a single deadpan weather forecast line for an invented city to
/output/entry.txt, as the make.fun program/v1 harness requires.

The line is fixed and deterministic: the same forecast every run. It
names a city that does not exist (Crumpleford), gives its weather in the
flat, confident tone of a TV meteorologist, and lands its joke with a
concrete image and numbers -- rain falling sideways at 40 miles an hour,
which the town council has officially ruled counts as dry.
"""

import os
import sys

FORECAST = (
    "In Crumpleford, a high of 54 with rain falling sideways at "
    "40 miles an hour, which the town council has officially "
    "ruled counts as dry."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> int:
    line = FORECAST
    if not line.strip():
        print("error: forecast line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: forecast line is {len(line)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"({len(line)} characters written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
