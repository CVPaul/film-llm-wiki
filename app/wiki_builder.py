from __future__ import annotations

import json
from pathlib import Path

from .models import FilmEntry, SourceNote

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
ENTRIES_DIR = BASE_DIR / "data" / "entries"


def ensure_dirs() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    ENTRIES_DIR.mkdir(parents=True, exist_ok=True)


def sample_entry() -> FilmEntry:
    return FilmEntry(
        slug="inception-2010",
        title="Inception",
        year=2010,
        director="Christopher Nolan",
        genres=["Sci-Fi", "Thriller", "Heist"],
        themes=["memory", "grief", "reality", "guilt", "dreams"],
        logline="A skilled extractor enters layered dreams to plant an idea in a target's mind.",
        synopsis=(
            "Dom Cobb leads a team into a multi-layer dream mission while wrestling with grief, "
            "memory, and the instability of reality."
        ),
        characters=["Dom Cobb", "Ariadne", "Arthur", "Mal", "Saito", "Eames", "Fischer"],
        motifs=["spinning top", "elevators", "limbo", "architecture", "time dilation"],
        related_films=["Memento", "Paprika", "Shutter Island"],
        sources=[
            SourceNote(
                title="Analytical note on grief and reality in Inception",
                source_type="essay",
                summary="Explains how Cobb's grief distorts the mission and blurs dream logic with emotional memory.",
            ),
            SourceNote(
                title="Production synopsis",
                source_type="synopsis",
                summary="Summarizes the layered heist structure and the role of dream architecture.",
            ),
        ],
    )


def write_entry(entry: FilmEntry) -> Path:
    ensure_dirs()
    output = ENTRIES_DIR / f"{entry.slug}.json"
    output.write_text(entry.model_dump_json(indent=2, ensure_ascii=False), encoding="utf-8")
    return output


def load_entries() -> list[FilmEntry]:
    ensure_dirs()
    entries: list[FilmEntry] = []
    for path in sorted(ENTRIES_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        entries.append(FilmEntry(**data))
    if not entries:
        bootstrap_sample_data()
        for path in sorted(ENTRIES_DIR.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            entries.append(FilmEntry(**data))
    return entries


def bootstrap_sample_data() -> None:
    ensure_dirs()
    raw_samples = {
        "inception_notes.md": "# Inception notes\n\nA film about dreams, grief, and unstable reality. Cobb's emotional conflict is central.",
        "blade-runner-2049_notes.md": "# Blade Runner 2049 notes\n\nA neo-noir about artificial memory, loneliness, and personhood.",
        "parasite_notes.md": "# Parasite notes\n\nA class thriller about hierarchy, space, performance, and domestic power.",
    }
    for filename, content in raw_samples.items():
        target = RAW_DIR / filename
        if not target.exists():
            target.write_text(content, encoding="utf-8")

    bundled_entries = {
        "inception-2010.json": sample_entry(),
        "blade-runner-2049.json": FilmEntry(
            slug="blade-runner-2049",
            title="Blade Runner 2049",
            year=2017,
            director="Denis Villeneuve",
            genres=["Sci-Fi", "Neo-Noir", "Drama"],
            themes=["identity", "memory", "desire", "loneliness", "collapse"],
            logline="A replicant detective uncovers evidence that destabilizes the boundary between artificial life and personhood.",
            synopsis="Officer K investigates a buried secret that could reorder the political and emotional logic of the Blade Runner world, forcing him to confront whether memory can ground a real self.",
            characters=["K", "Joi", "Deckard", "Luv", "Wallace", "Ana Stelline"],
            motifs=["holograms", "eyes", "ruins", "dust", "industrial monuments"],
            related_films=["Blade Runner", "Her", "Ghost in the Shell"],
            sources=[
                SourceNote(
                    title="Noir personhood analysis",
                    source_type="essay",
                    summary="Explains how the film connects artificial memory to fragile personhood and emotional legitimacy.",
                ),
                SourceNote(
                    title="Visual worldbuilding synopsis",
                    source_type="synopsis",
                    summary="Summarizes the detective structure, ecological decay, and monumental urban emptiness.",
                ),
            ],
        ),
        "parasite-2019.json": FilmEntry(
            slug="parasite-2019",
            title="Parasite",
            year=2019,
            director="Bong Joon-ho",
            genres=["Thriller", "Dark Comedy", "Drama"],
            themes=["class", "shame", "mobility", "labor", "domestic power"],
            logline="A poor family infiltrates a wealthy household, exposing class hierarchy through performance, architecture, and violence.",
            synopsis="Parasite stages class conflict through a series of escalating deceptions inside a carefully designed home, where space itself reveals who belongs above, below, and out of sight.",
            characters=["Kim Ki-taek", "Kim Ki-woo", "Kim Ki-jung", "Chung-sook", "Park Dong-ik", "Yeon-kyo", "Moon-gwang"],
            motifs=["stairs", "semi-basement", "rain", "windows", "concealed rooms"],
            related_films=["Memories of Murder", "Burning", "Shoplifters"],
            sources=[
                SourceNote(
                    title="Architecture and class analysis",
                    source_type="essay",
                    summary="Shows how vertical movement and domestic architecture make class hierarchy spatially visible.",
                ),
                SourceNote(
                    title="Thematic synopsis",
                    source_type="synopsis",
                    summary="Summarizes the family's infiltration plot and the way tone shifts intensify social critique.",
                ),
            ],
        ),
    }

    for filename, entry in bundled_entries.items():
        target = ENTRIES_DIR / filename
        if not target.exists():
            target.write_text(entry.model_dump_json(indent=2, ensure_ascii=False), encoding="utf-8")
