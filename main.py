"""Entry for make.fun bounty: The Funniest One-Line Excuse for Falling Asleep in a Meeting."""

import os

LIMIT = 160
LINE = "I wasn't asleep; I was stress-testing my eyelids while your slide said synergy for the ninth time. The snore was applause."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
