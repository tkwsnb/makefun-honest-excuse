from pathlib import Path

EARLY_WEEK = (
    "I missed the deadline because I spent Monday making it look manageable, "
    "Tuesday discovering it wasn't"
)
LATE_WEEK = (
    "Wednesday avoiding the document, "
    "and Thursday hoping your calendar would develop amnesia."
)
ENTRY = ", ".join((EARLY_WEEK, LATE_WEEK))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
