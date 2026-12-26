import os
from pathlib import Path

ENTRY = (
    "Mayo edge-to-edge outside 2 sourdough slices; fill with grated sharp "
    "cheddar, mozzarella and 1 American slice; low heat 3–4 min/side till "
    "deep gold, lid on last minute, rest 1 min, cut diagonally."
)
LIMIT = 200


def validate(text: str) -> str:
    assert text == text.strip() + "\n"
    assert 1 <= len(text) <= LIMIT, len(text)
    return text


def main() -> None:
    text = validate(ENTRY + "\n")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
