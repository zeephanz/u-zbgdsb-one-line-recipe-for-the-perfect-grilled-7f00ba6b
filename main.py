"""One-line recipe for the perfect grilled cheese sandwich."""

import os

LINE = (
    "Toast the inside faces of thick sourdough first, pile on 90g grated "
    "sharp cheddar and Gruyere to the edges, thinly butter the outsides, "
    "and cook low 4 minutes a side until deep gold and oozing."
)


OUTPUT = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n"


if __name__ == "__main__":
    main()
