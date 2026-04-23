from __future__ import annotations

import argparse

from .processor import add_derived_columns, count_orders_by_weekday, create_zip_archive, load_orders, write_orders


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Process order CSV data and add derived columns.")
    parser.add_argument("--input", default="data/orders.csv", help="Path to source orders CSV")
    parser.add_argument("--output", default="output/orders_with_features.csv", help="Path to output CSV")
    parser.add_argument("--archive", default="output/orders_source.zip", help="Path to source ZIP archive")
    parser.add_argument("--weekday", default="3", help="Weekday value to count")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    orders = load_orders(args.input)
    enriched_orders = add_derived_columns(orders)

    write_orders(args.output, enriched_orders)
    create_zip_archive(args.input, args.archive)

    weekday_count = count_orders_by_weekday(enriched_orders, args.weekday)
    print(f"Orders with order_dow == {args.weekday}: {weekday_count}")
    print(f"Wrote enriched orders to: {args.output}")
    print(f"Wrote source archive to: {args.archive}")


if __name__ == "__main__":
    main()
