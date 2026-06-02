import re
from collections import Counter

import pandas as pd


def print_hi(name: str) -> None:
    print(f"Hi, {name}")


def read_csv(path: str) -> pd.DataFrame:
    # Read everything as string so we can inspect the original CSV formats
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    return df


def classify_value(value: str) -> str:
    value = value.strip()

    if value == "":
        return "empty"

    if re.fullmatch(r"TRUE|FALSE|True|False|true|false", value):
        return "boolean"

    if re.fullmatch(r"-?\d+", value):
        return "integer"

    if re.fullmatch(r"-?\d+\.\d+", value):
        return "decimal"

    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return "date"

    if re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} UTC[+-]\d{2}", value):
        return "datetime_with_timezone"

    if re.fullmatch(r"[A-Z]\d+_\d+", value):
        return "ticket_id"

    if re.fullmatch(r"\d+\.\d+\.\d+\.\d+", value):
        return "ip_address"

    if "." in value and " " not in value:
        return "domain_or_hostname"

    return "text"


def analyze_csv_format(data: pd.DataFrame) -> None:
    print("\n=== CSV SHAPE ===")
    print(f"Rows: {len(data)}")
    print(f"Columns: {len(data.columns)}")

    print("\n=== COLUMNS ===")
    for column in data.columns:
        print(f"- {column}")

    print("\n=== FORMAT ANALYSIS BY COLUMN ===")

    for column in data.columns:
        values = data[column].astype(str)

        format_counts = Counter(classify_value(value) for value in values)

        empty_count = format_counts.get("empty", 0)
        non_empty_count = len(values) - empty_count
        unique_count = values.nunique()

        print(f"\nColumn: {column}")
        print(f"  Total values: {len(values)}")
        print(f"  Non-empty values: {non_empty_count}")
        print(f"  Empty values: {empty_count}")
        print(f"  Unique values: {unique_count}")
        print("  Detected formats:")

        for detected_format, count in format_counts.most_common():
            print(f"    {detected_format}: {count}")


if __name__ == "__main__":
    print_hi("PyCharm")

    path = "incidents (6).csv"
    df = read_csv(path)

    analyze_csv_format(df)