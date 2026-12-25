"""Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt.
The angle is a sleep-data chain of custody: by 2030 the doctor asks
the watch, the watch asks another device, and the person who actually
slept is the last to know how it went.
"""

import os

PREDICTION = (
    "By 2030, your doctor will ask your watch how you slept, your "
    "watch will ask your mattress, and you'll be the last to know."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
