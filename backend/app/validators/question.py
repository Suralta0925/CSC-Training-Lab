"""Quality checks applied to every question before it can be used. Invalid questions are rejected."""

from app.generators.base import QuestionDraft


def validate(q: QuestionDraft, *, seen_hashes: set[str] | None = None) -> list[str]:
    """Returns a list of problems; an empty list means the question is valid."""
    p: list[str] = []
    if not q.stem or not q.stem.strip():
        p.append("empty stem")
    n = len(q.options)
    if n < 2:
        p.append("fewer than two options")
    if any(not isinstance(o, str) or not o.strip() for o in q.options):
        p.append("empty option")
    norm = [" ".join(o.split()) for o in q.options]  # case matters (capitalization items)
    if len(set(norm)) != len(norm):
        p.append("duplicate options")
    if not (0 <= q.answer < n):
        p.append("answer key out of range")
    if len(q.explanations) != n or any(not e or not e.strip() for e in q.explanations):
        p.append("every option needs an explanation")
    if q.difficulty not in (1, 2, 3):
        p.append("difficulty must be 1, 2 or 3")
    if q.leaf_key.count("/") < 1:
        p.append("invalid category key")
    if seen_hashes is not None and q.content_hash() in seen_hashes:
        p.append("duplicate within session")
    return p


def is_valid(q: QuestionDraft, **kw) -> bool:
    return not validate(q, **kw)
