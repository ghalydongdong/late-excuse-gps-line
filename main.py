"""Funniest one-line excuse for being late (max 200 chars)."""
import os

TEXT = (
    "Sorry I'm late: my GPS said 'recalculating' with such confidence I "
    "assumed it had a plan. It did not. Neither did I. We toured three "
    "postcodes together."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
