from __future__ import annotations

import json
from pathlib import Path

from .qa import answer_question
from .updater import incremental_update
from .wiki_builder import bootstrap_sample_data, load_entries


def render_entry(entry) -> str:
    return json.dumps(entry.model_dump(), ensure_ascii=False, indent=2)


def app_text() -> str:
    bootstrap_sample_data()
    entries = load_entries()
    primary = entries[0]
    qa = answer_question("What are the core themes of Inception?", entries)
    lines = [
        "Film LLM Wiki Demo",
        "=" * 18,
        "",
        "Featured entry:",
        render_entry(primary),
        "",
        "Sample Q&A:",
        qa.answer,
        f"Sources: {', '.join(qa.supporting_sources)}",
        "",
        "Incremental update example:",
    ]
    updated = incremental_update(
        primary.slug,
        "New thematic note",
        "This update emphasizes memory, identity, and surveillance as linked themes.",
    )
    lines.append(f"Updated themes: {', '.join(updated.themes)}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(app_text())
