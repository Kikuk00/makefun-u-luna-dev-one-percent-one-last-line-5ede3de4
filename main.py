"""One Percent, One Last Line — a dying phone's final words."""

import os

LINE = (
    "I spent my last 1% holding back your 2:47 a.m. 'u up?' text "
    "to your ex Marcus, Jenna — the third one tonight. "
    "Die with dignity; I already did."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
