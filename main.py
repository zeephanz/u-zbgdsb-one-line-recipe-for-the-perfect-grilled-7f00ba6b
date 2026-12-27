"""Entry: Parmesan-Mayo Lid Melt.

Single-sentence recipe, 194 chars (gate: 1-200, single line).
Finisher revision: length guard + atomic write, line unchanged.
Tested by finisher: writes the exact 194-char line to /output/entry.txt.
"""
import os

LINE = 'Spread mayo and grated Parmesan edge-to-edge on thick sourdough, fill with 60g sharp cheddar, 60g Gruyère and a Dijon whisper, cook low 4min/side under a lid, press once, rest 1min for the pull.'


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
