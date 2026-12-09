"""Entry for The Funniest Lazy One-Liner: write one lazy joke to /output/entry.txt."""

import os

LINE = "I'm not procrastinating, I'm delegating to Future Me, who has never once shown up to work."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
