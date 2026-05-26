#!/usr/bin/env python3
"""Parse file metadata for safe file organization."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import re
from typing import Optional


GENERIC_DIR_NAMES = {
    "",
    ".",
    "..",
    "desktop",
    "downloads",
    "documents",
    "files",
    "misc",
    "mixed",
}

SOURCE_PREFIX_RULES = {
    "img_": "Camera",
    "screenshot": "Screenshot",
    "wechat": "WeChat",
    "wx": "WeChat",
    "telegram": "Telegram",
    "slack": "Slack",
    "invoice": "Invoice",
    "bill": "Billing",
}

DATE_PATTERNS = [
    re.compile(r"(?<!\d)(20\d{2})[-_](0[1-9]|1[0-2])[-_](0[1-9]|[12]\d|3[01])(?!\d)"),
    re.compile(r"(?<!\d)(20\d{2})(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])(?!\d)"),
]

INVALID_CHARS = re.compile(r"[^A-Za-z0-9._-]+")
MULTI_UNDERSCORES = re.compile(r"_+")


@dataclass
class FileMetadata:
    source_path: Path
    date: datetime
    date_str: str
    file_type: str
    source: str
    original_stem: str
    extension: str



def sanitize_component(text: str, fallback: str = "Unknown", max_len: int = 48) -> str:
    cleaned = text.strip().replace(" ", "_")
    cleaned = INVALID_CHARS.sub("_", cleaned)
    cleaned = MULTI_UNDERSCORES.sub("_", cleaned).strip("._-")
    if not cleaned:
        return fallback
    return cleaned[:max_len]



def parse_date_from_filename(name: str) -> Optional[datetime]:
    for pattern in DATE_PATTERNS:
        match = pattern.search(name)
        if not match:
            continue
        year, month, day = match.groups()
        try:
            return datetime(int(year), int(month), int(day))
        except ValueError:
            continue
    return None



def pick_datetime(path: Path) -> datetime:
    date_in_name = parse_date_from_filename(path.name)
    if date_in_name:
        return date_in_name

    stats = path.stat()
    if stats.st_mtime:
        return datetime.fromtimestamp(stats.st_mtime)
    return datetime.fromtimestamp(stats.st_ctime)



def infer_source(path: Path) -> str:
    parent_name = path.parent.name.strip()
    parent_key = parent_name.lower()

    if parent_key and parent_key not in GENERIC_DIR_NAMES:
        return sanitize_component(parent_name, fallback="Unknown")

    lower_name = path.name.lower()
    for prefix, source in SOURCE_PREFIX_RULES.items():
        if lower_name.startswith(prefix):
            return source

    return "Unknown"



def infer_file_type(path: Path) -> str:
    if not path.suffix:
        return "NOEXT"
    return sanitize_component(path.suffix[1:].upper(), fallback="NOEXT", max_len=16)



def build_standard_filename(meta: FileMetadata, stem_limit: int = 72) -> str:
    clean_stem = sanitize_component(meta.original_stem, fallback="file", max_len=stem_limit)
    base = f"{meta.date_str}_{meta.source}_{clean_stem}"
    ext = meta.extension
    return f"{base}{ext}"



def parse_file_metadata(path: Path) -> FileMetadata:
    resolved = path.resolve()
    dt = pick_datetime(resolved)
    date_str = dt.strftime("%Y-%m-%d")
    file_type = infer_file_type(resolved)
    source = infer_source(resolved)

    return FileMetadata(
        source_path=resolved,
        date=dt,
        date_str=date_str,
        file_type=file_type,
        source=source,
        original_stem=resolved.stem,
        extension=resolved.suffix,
    )
