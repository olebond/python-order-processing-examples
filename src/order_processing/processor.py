from __future__ import annotations

import csv
import zipfile
from datetime import date, timedelta
from pathlib import Path

MORNING_HOURS = {"05", "06", "07", "08", "09", "10"}


def load_orders(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def add_derived_columns(orders: list[dict[str, str]], start_date: date = date(2000, 1, 1)) -> list[dict[str, str]]:
    enriched_orders = []

    for order in orders:
        enriched_order = dict(order)
        hour = enriched_order.get("order_hour_of_day", "")
        days_since_prior_order = _safe_int(enriched_order.get("days_since_prior_order", "0"))

        enriched_order["morning_order"] = "yes" if hour in MORNING_HOURS else "no"
        enriched_order["date_ordered"] = (start_date + timedelta(days=days_since_prior_order)).isoformat()
        enriched_orders.append(enriched_order)

    return enriched_orders


def count_orders_by_weekday(orders: list[dict[str, str]], weekday: str) -> int:
    return sum(1 for order in orders if order.get("order_dow") == weekday)


def write_orders(path: str | Path, orders: list[dict[str, str]]) -> None:
    if not orders:
        raise ValueError("orders cannot be empty")

    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(orders[0].keys()))
        writer.writeheader()
        writer.writerows(orders)


def create_zip_archive(source_path: str | Path, archive_path: str | Path) -> None:
    source_path = Path(source_path)
    archive_path = Path(archive_path)
    archive_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as zip_file:
        zip_file.write(source_path, arcname=source_path.name)


def _safe_int(value: str) -> int:
    if value == "":
        return 0
    try:
        return int(float(value))
    except ValueError:
        return 0
