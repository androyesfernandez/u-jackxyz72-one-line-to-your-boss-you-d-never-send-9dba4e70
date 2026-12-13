"""Write the one-line entry to /output/entry.txt."""

from pathlib import Path

LINE = "You denied my $18 cab home after the 1 a.m. deploy 'per policy.' Finance cc'd me your $240 'team morale' steak receipt — table for two: you and your brother."
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Create the output directory if needed and write the entry line."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
