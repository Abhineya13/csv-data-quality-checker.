# CSV Data Quality Checker

A lightweight Python command-line tool for identifying common data quality issues in CSV files. It uses only the Python standard library.

## Features

- Counts valid and malformed records
- Identifies duplicate rows
- Measures blank fields and percentage completeness for each column
- Prints a readable summary or structured JSON
- Includes automated unit tests

## Quick start

Requires Python 3.9 or later. No third-party packages needed.

```bash
python data_quality.py sample_data.csv
```

Example output:

```text
File: sample_data.csv
Valid rows: 4
Malformed rows: 0
Duplicate rows: 1
Column completeness:
  name: 100.0% complete (0 blanks)
  department: 100.0% complete (0 blanks)
  score: 75.0% complete (1 blanks)
```

For JSON output:

```bash
python data_quality.py sample_data.csv --json
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## Design decisions

A duplicate is an exact match across all columns after trimming leading and trailing whitespace. Rows with too many or too few fields are counted as malformed and excluded from completeness calculations. An empty dataset (with headings but no data) reports 100% completeness by convention; no observations exist to inspect.

## Future improvements

- Support data-type validation and configurable rules
- Produce a downloadable HTML report
- Compare quality metrics between CSV files
