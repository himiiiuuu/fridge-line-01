"""Your Fridge's Funniest One-Line Complaint About You.

Writes one line to /output/entry.txt, creating /output when needed
(and falling back to ./output/entry.txt for local runs).
"""

import os

LINE = (
    "At 1 a.m. you stand in my light eating shredded cheese straight "
    "from the bag by the handful, and out of respect we both call it a salad."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
