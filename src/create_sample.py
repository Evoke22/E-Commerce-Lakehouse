import csv
from itertools import islice
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

SOURCE_FILE = BASE_DIR / "data" / "2019-Oct.csv"
OUTPUT_FILE = BASE_DIR / "data" / "oct_sample.csv"

SAMPLE_SIZE = 100_000

def create_sample():
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(
            f"Source file not found: {SOURCE_FILE}"
        )

    with open(
        SOURCE_FILE,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as source, open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
        newline=""
    ) as target:

        reader = csv.reader(source)
        writer = csv.writer(target)

        header = next(reader)
        writer.writerow(header)

        row_count = 0

        for row in islice(reader, SAMPLE_SIZE):
            writer.writerow(row)
            row_count += 1

    print(f"Records extracted: {row_count:,}")
    print(f"Output file: {OUTPUT_FILE}")
    print(
        f"File size: "
        f"{OUTPUT_FILE.stat().st_size / 1024**2:.2f} MB"
    )

if __name__ == "__main__":
    create_sample()