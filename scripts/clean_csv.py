import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}

DEFAULT_ENCODING = 'utf-8-sig'

def drop_empty(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [r for r in rows if any(r.values())]

def count_missing(rows: list[dict[str, str]], key: str) -> int:
    return sum(1 for r in rows if not r.get(key))
# rev 11 (2026-12-16): simplify setup (check=137ms, ref=9233)
# rev 12 (2026-12-25): tweak handling (check=185ms, ref=da48)
