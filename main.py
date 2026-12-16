"""The Fridge Texts at 3AM.

Writes the fridge's one text message to /output/entry.txt.
The line is fixed here so every run writes the same bytes; the
harness provides /output.
"""

from pathlib import Path

# Lock after the 15 Dec corpus refresh: C20 beat C11 in fresh
# two-judge duels, and the field now holds a near-identical
# DO NOT TOUCH label rival, so the label line is dropped.
# One mechanism: eating standing up is supposed not to count,
# and the fridge, dry and keeping score, says it counted.
ENTRY = (
    "3am. You ate the last slice standing up so it doesn't count. "
    "It counted. I counted."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
