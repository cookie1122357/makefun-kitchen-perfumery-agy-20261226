"""Entry script for the Kitchen Perfumery: An Inspired-by Black Opium Recipe competition."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "Combine 20 g perfumer’s alcohol with 3 g coffee absolute, 2 g vanilla tincture, "
    "1.5 g jasmine sambac absolute, and 1 g orange-blossom absolute in a dark glass bottle; "
    "cap and swirl, macerate in a cool drawer for 3 weeks while shaking every few days, "
    "rest for 1 week, filter, then patch-test a drop on your inner elbow for 24 hours before wearing."
)


def main() -> None:
    """Write the competition entry text to OUTPUT_PATH."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
