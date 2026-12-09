"""Entry for The Funniest Lazy One-Liner: write the chosen lazy joke to /output/entry.txt."""

import os

_SETUP = "My alarm doesn't have a snooze button anymore"
_PAYOFF = "we negotiated it down to a suggestion."
JOKE = _SETUP + "; " + _PAYOFF


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
