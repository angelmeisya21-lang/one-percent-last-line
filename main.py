"""Entry for the make.fun bounty: One Percent, One Last Line.

Writes one dramatic, funny final line from a smartphone at 1 percent
battery to /output/entry.txt. The gate accepts UTF-8 text of 1 to 159
characters, so the line is checked before it is written.

The joke is a small scene everyone knows: at 1 percent the phone dims
its screen, turns its battery icon red, and closes apps to survive —
and its owner, instead of finding a charger, opens the camera, one of
the hungriest things on the phone. The repeated "The camera." is the
dying phone's disbelief, and the punch lands last.
"""
import os

LINE = (
    "One percent left. I dimmed my screen, begged in red, closed your "
    "apps — and you opened the camera. The camera."
)
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 159:
        raise SystemExit(f"line is {len(LINE)} characters, gate is 1-159")
    os.makedirs(DST_DIR, exist_ok=True)
    with open(DST, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {DST} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
