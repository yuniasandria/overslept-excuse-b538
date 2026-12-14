"""Writes one oversleeping excuse line to the entry output file."""

import os

LINE = (
    "I counted sheep to fall asleep; at 6 a.m. one demanded a recount, "
    "and we didn't finish until 9:40."
)


def main() -> None:
    # Gate guard: the bounty accepts 1 to 120 characters, one line.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and LINE.strip() == LINE
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
