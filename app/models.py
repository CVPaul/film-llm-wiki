from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field


class SourceNote(BaseModel):
    title: str
    source_type: str = Field(description="review, synopsis, essay, interview, note")
    summary: str
    url: str | None = None


class FilmEntry(BaseModel):
    slug: str
    title: str
    year: int
    director: str
    genres: List[str]
    themes: List[str]
    logline: str
    synopsis: str
    characters: List[str]
    motifs: List[str]
    related_films: List[str] = []
    sources: List[SourceNote]


class QaResult(BaseModel):
    question: str
    answer: str
    supporting_entries: List[str]
    supporting_sources: List[str]
