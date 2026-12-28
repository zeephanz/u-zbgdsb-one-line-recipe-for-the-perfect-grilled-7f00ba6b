"""Write the one-line grilled cheese recipe entry to /output/entry.txt.

The judged line is fixed: one sentence, 199 characters, naming the
bread, the cheese blend and amount, the fat on the crust, the low
heat and timing, and the Parmesan frico trick. This program only
validates that shape and writes the line out unchanged.
"""

import os

LINE = (
    "Spread thin mayo and grated Parmesan on outsides of 2 thick "
    "sourdough slices, fill edge-to-edge with ½ cup grated "
    "cheddar-mozzarella, cook low 3–4 min/side, lid on minute one, "
    "for a lacy frico crust."
)


def validate(line: str) -> None:
    if "\n" in line or len(line) > 200:
        raise SystemExit("entry must be one line of at most 200 characters")
    if not line.endswith(".") or line.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "./entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise SystemExit("written entry does not match the judged line")


if __name__ == "__main__":
    main()
