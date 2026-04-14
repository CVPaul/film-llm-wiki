from __future__ import annotations

from pathlib import Path

from .models import FilmEntry, SourceNote
from .wiki_builder import load_entries, write_entry


def incremental_update(slug: str, source_title: str, source_summary: str) -> FilmEntry:
    entries = load_entries()
    target = next((entry for entry in entries if entry.slug == slug), None)
    if target is None:
        raise ValueError(f"Unknown slug: {slug}")

    target.sources.append(
        SourceNote(
            title=source_title,
            source_type="note",
            summary=source_summary,
        )
    )

    lowered = source_summary.lower()
    for keyword in ["identity", "technology", "surveillance", "memory", "desire", "violence"]:
        if keyword in lowered and keyword not in target.themes:
            target.themes.append(keyword)

    write_entry(target)
    return target
