#!/usr/bin/env python3
"""Generate scan-only file reports."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List


REPORT_NAME = "organization-report.csv"



def write_csv_report(records: List[Dict[str, str]], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / REPORT_NAME

    fieldnames = ["source_path", "source", "type", "date"]

    with report_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({k: record.get(k, "") for k in fieldnames})

    return report_path



def summarize_records(records: List[Dict[str, str]]) -> Dict[str, int]:
    unknown_source = sum(1 for r in records if r.get("source") == "Unknown")
    return {
        "total": len(records),
        "unknown_source": unknown_source,
    }
