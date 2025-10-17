#!/usr/bin/env python3
import argparse
import csv
import sys
from pathlib import Path
from typing import List, Dict, Any

from reports.average_rating import generate_average_rating_report


def load_data_from_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    data = []
    for file_path in file_paths:
        path = Path(file_path)
        if not path.is_file():
            print(f"Error: File not found: {file_path}", file=sys.stderr)
            sys.exit(1)
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['rating'] = float(row['rating'])
                data.append(row)
    return data


def main():
    parser = argparse.ArgumentParser(description="Generate reports from product CSV files.")
    parser.add_argument('--files', nargs='+', required=True, help='List of CSV files to process')
    parser.add_argument('--report', required=True, choices=['average-rating'], help='Type of report to generate')
    args = parser.parse_args()

    data = load_data_from_files(args.files)

    if args.report == 'average-rating':
        report_data = generate_average_rating_report(data)
    else:
        print(f"Error: Unknown report type '{args.report}'", file=sys.stderr)
        sys.exit(1)

    try:
        from tabulate import tabulate
        print(tabulate(report_data, headers="keys", tablefmt="grid"))
    except ImportError:
        print("Brand          | Average Rating")
        print("---------------|---------------")
        for row in report_data:
            print(f"{row['brand']:<14} | {row['average_rating']:.2f}")


if __name__ == '__main__':
    main()