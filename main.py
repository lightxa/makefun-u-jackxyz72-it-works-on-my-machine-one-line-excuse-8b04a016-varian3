"""One line excuse entry."""

from pathlib import Path

LINE = (
    "It works on my machine because utils.js was never committed; "
    "the only complete copy of this app is an unsaved file on my laptop."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
