"""Last Words at 1 Percent entry.

A dying phone spends its final percent as a flashlight while its owner
hunts for the charger. The program writes that one farewell line to
entry.txt in the output directory, byte for byte the same every run.
"""

import os

LINE = (
    "With my last 1%, I lit the room while you hunted for my charger. "
    "We found your keys and a loose french fry, and my replacement, already in your other hand."
)


def main() -> None:
    # The gate wants UTF-8 text of 1 to 200 characters, never blank,
    # and a single line: no newline may sneak into the farewell itself.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
