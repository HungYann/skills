#!/usr/bin/env python3
"""Scan files and export source_path/source/type/date only."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, Iterable, List, Set

from file_parser import parse_file_metadata
from report_generator import summarize_records, write_csv_report


DEFAULT_EXCLUDES = {".git", "node_modules", "Library"}



def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scan files and export minimal metadata")
    parser.add_argument("--input", required=True, help="Input folder to scan")
    parser.add_argument("--output", required=True, help="Output folder for the CSV report")
    parser.add_argument(
        "--exclude",
        default=",".join(sorted(DEFAULT_EXCLUDES)),
        help="Comma-separated folder names to ignore",
    )
    parser.add_argument(
        "--preview-limit",
        type=int,
        default=20,
        help="Number of rows to preview in terminal",
    )
    return parser.parse_args()



def list_files(root: Path, excludes: Set[str], output_root: Path) -> Iterable[Path]:
    report_path = output_root / "organization-report.csv"
    for path in root.rglob("*"):
        if not path.is_file():
            continue

        if any(part in excludes for part in path.parts):
            continue

        # Skip generated report file, and skip output subtree when output is nested in input.
        if path == report_path:
            continue
        if output_root != root:
            try:
                path.relative_to(output_root)
                continue
            except ValueError:
                pass

        yield path



def scan_files(args: argparse.Namespace) -> List[Dict[str, str]]:
    input_root = Path(args.input).expanduser().resolve()
    output_root = Path(args.output).expanduser().resolve()

    if not input_root.exists() or not input_root.is_dir():
        raise ValueError(f"Input directory does not exist or is not a directory: {input_root}")

    excludes = {x.strip() for x in args.exclude.split(",") if x.strip()}

    records: List[Dict[str, str]] = []
    for src in list_files(input_root, excludes, output_root):
        meta = parse_file_metadata(src)
        records.append(
            {
                "source_path": str(meta.source_path),
                "source": meta.source,
                "type": meta.file_type,
                "date": meta.date_str,
            }
        )

    return records



def print_preview(records: List[Dict[str, str]], limit: int) -> None:
    print("# File Scan Preview")
    print("source_path,source,type,date")
    for row in records[: max(limit, 0)]:
        print(f"{row['source_path']},{row['source']},{row['type']},{row['date']}")



def print_summary(summary: Dict[str, int], report_path: Path) -> None:
    print("# File Scan Summary")
    print(f"Total files: {summary['total']}")
    print(f"Unknown source: {summary['unknown_source']}")
    print(f"Report: {report_path}")



def main() -> int:
    args = parse_args()
    records = scan_files(args)

    output_root = Path(args.output).expanduser().resolve()
    report_path = write_csv_report(records, output_root)
    summary = summarize_records(records)

    print_preview(records, args.preview_limit)
    print_summary(summary, report_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
