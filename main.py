"""One-line excuse for being late to work, fresh take."""

import os

LINE = (
    "Sorry I'm late — my alarm and I had a negotiation, "
    "and it won by staying silent."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # one line, short and speakable


if __name__ == "__main__":
    main()
