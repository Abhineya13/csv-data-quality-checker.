"""Inspect a CSV file for basic data quality issues (standard library only)."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def inspect_csv(path: Path) -> dict:
    """Return a summary of blank fields, duplicate records and column completeness."""
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("The file has no column headings.")
        columns = list(reader.fieldnames)
        if any(not column or not column.strip() for column in columns):
            raise ValueError("Every column must have a heading.")
        if len(columns) != len(set(columns)):
            raise ValueError("Column headings must be unique.")

        blank_counts = Counter({column: 0 for column in columns})
        seen = set()
        row_count = 0
        duplicates = 0
        malformed_rows = 0
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                malformed_rows += 1
                continue
            row_count += 1
            values = tuple((row[column] or "").strip() for column in columns)
            if values in seen:
                duplicates += 1
            else:
                seen.add(values)
            for column, value in zip(columns, values):
                if not value:
                    blank_counts[column] += 1

    return {
        "file": path.name,
        "valid_rows": row_count,
        "malformed_rows": malformed_rows,
        "duplicate_rows": duplicates,
        "columns": {
            column: {
                "blank_values": blank_counts[column],
                "completeness_percent": round(
                    100 * (row_count - blank_counts[column]) / row_count, 1
                ) if row_count else 100.0,
            }
            for column in columns
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Check CSV data quality")
    parser.add_argument("csv_file", type=Path, help="CSV file to inspect")
    parser.add_argument("--json", action="store_true", help="Print a JSON report")
    args = parser.parse_args()
    try:
        result = inspect_csv(args.csv_file)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(1, f"Unable to inspect CSV: {error}\n")

    if args.json:
        print(json.dumps(result, indent=2))
        return
    print(f"File: {result['file']}")
    print(f"Valid rows: {result['valid_rows']}")
    print(f"Malformed rows: {result['malformed_rows']}")
    print(f"Duplicate rows: {result['duplicate_rows']}")
    print("Column completeness:")
    for column, details in result["columns"].items():
        print(f"  {column}: {details['completeness_percent']}% complete "
              f"({details['blank_values']} blanks)")


if __name__ == "__main__":
    main()
