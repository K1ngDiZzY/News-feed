from __future__ import annotations

from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[1]


def resolve_output_path(filename: str) -> str:
    path = Path(filename)
    if path.is_absolute():
        return str(path)
    return str(_PROJECT_ROOT / path)


def get_existing_entries(filename: str) -> set[str]:
    resolved_filename = resolve_output_path(filename)
    existing_entries: set[str] = set()
    try:
        with open(resolved_filename, 'r', encoding='utf-8') as file:
            for line in file:
                if line.startswith('Link: '):
                    url = line[len('Link: '):].strip()
                    if url:
                        existing_entries.add(url)
    except FileNotFoundError:
        pass
    return existing_entries


__all__ = ['get_existing_entries', 'resolve_output_path']
