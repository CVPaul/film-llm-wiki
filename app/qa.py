from __future__ import annotations

from .models import FilmEntry, QaResult


def answer_question(question: str, entries: list[FilmEntry]) -> QaResult:
    q = question.lower().strip()
    if not q:
        return QaResult(
            question=question,
            answer="Ask about a film, director, theme, or motif.",
            supporting_entries=[],
            supporting_sources=[],
        )

    matched = []
    for entry in entries:
        haystacks = [
            entry.title.lower(),
            entry.director.lower(),
            " ".join(entry.themes).lower(),
            " ".join(entry.motifs).lower(),
            entry.synopsis.lower(),
        ]
        if any(token in h for h in haystacks for token in q.split() if len(token) > 2):
            matched.append(entry)

    if not matched:
        matched = entries[:1]

    primary = matched[0]
    answer = (
        f"{primary.title} ({primary.year}) by {primary.director} is best framed through themes of "
        f"{', '.join(primary.themes[:3])}. The wiki summary says: {primary.synopsis}"
    )

    return QaResult(
        question=question,
        answer=answer,
        supporting_entries=[entry.title for entry in matched],
        supporting_sources=[source.title for source in primary.sources],
    )
