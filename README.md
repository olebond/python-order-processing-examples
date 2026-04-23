# Python Order Processing Examples

Small Python data processing project based on an orders CSV file.

The project reads order records, adds derived columns, writes an enriched CSV output, and creates a ZIP archive of the source file.

## What This Project Shows

- CSV reading and writing with Python standard library
- Derived feature creation
- Basic date handling
- Defensive parsing for numeric values
- CLI structure with `argparse`
- ZIP archive creation

## Project Structure

```text
src/order_processing/
  processor.py
  cli.py
data/
  orders.csv
docs/
  source_notes.md
```

## Derived Columns

- `morning_order`: marks orders placed between 05:00 and 10:00.
- `date_ordered`: creates a sample date from `days_since_prior_order`.

## Run Locally

```bash
PYTHONPATH=src python -m order_processing.cli
```

Outputs:

```text
output/orders_with_features.csv
output/orders_source.zip
```

## Interview Summary

This project demonstrates beginner-friendly Python data processing: reading CSV data, transforming records, handling simple business rules, and writing outputs in a repeatable CLI workflow.
