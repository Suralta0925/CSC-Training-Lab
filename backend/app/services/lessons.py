"""Concept lessons: hand-authored learning material attached to leaves (concepts), read from JSON, searched offline.

A lesson belongs to one or more leaf keys (several leaves can share one explanation). `status` says how far the content was checked:
"authored" = written and its arithmetic verified by tests, not yet reviewed by a second person. Search ranking lives here, not in the UI.
"""

import json
import re
from functools import lru_cache
from pathlib import Path

from sqlalchemy.orm import Session

from app.repositories import exam as repo

LESSON_DIR = Path(__file__).resolve().parents[1] / "resources" / "lessons"
SECTIONS = (
    "overview",
    "definition",
    "when",
    "principles",
    "formulas",
    "steps",
    "examples",
    "alternatives",
    "mistakes",
    "exercises",
)
_WORD = re.compile(r"[a-z0-9]+")


def words(text: str) -> list[str]:
    return _WORD.findall(text.lower())


@lru_cache(maxsize=1)
def load_all() -> tuple[dict, ...]:
    out = []
    for f in sorted(LESSON_DIR.glob("*.json")):
        out.extend(json.loads(f.read_text(encoding="utf-8")))
    return tuple(out)


def for_leaf(key: str) -> dict | None:
    return next((x for x in load_all() if key in x["leaves"]), None)


def leaf_keys_with_lessons() -> set[str]:
    return {k for x in load_all() for k in x["leaves"]}


def prerequisite_edges() -> list[dict]:
    """Lesson files are the source of truth for prerequisites; this feeds them into concept_prerequisites at seed time."""
    seen: set[tuple[str, str]] = set()
    out = []
    for lesson in load_all():
        for leaf in lesson["leaves"]:
            for req in lesson.get("prerequisites", []):
                if req != leaf and (leaf, req) not in seen:
                    seen.add((leaf, req))
                    out.append({"concept": leaf, "requires": req})
    return out


def _fields(lesson: dict) -> list[tuple[int, str]]:
    """(weight, text) pairs to search. Titles, aliases and formulas count more than body text."""
    f = (
        [(5, lesson["title"])]
        + [(4, a) for a in lesson.get("aliases", [])]
        + [(3, k) for k in lesson.get("keywords", [])]
    )
    f += [(3, fo["name"] + " " + fo["expr"]) for fo in lesson.get("formulas", [])]
    f += [(2, e["problem"]) for e in lesson.get("examples", [])]
    f += [(1, lesson.get(s, "")) for s in ("overview", "definition", "when")]
    f += [(1, t) for s in ("principles", "steps", "alternatives", "mistakes") for t in lesson.get(s, [])]
    return f


def _score(q: list[str], fields: list[tuple[int, str]]) -> int:
    """Every query word must start some word of the document; the score adds the best weight of each query word."""
    total = 0
    for w in q:
        best = 0
        for weight, text in fields:
            if weight > best and any(t.startswith(w) for t in words(text)):
                best = weight
        if best == 0:
            return 0
        total += best
    return total


def search(db: Session, query: str, limit: int = 20) -> list[dict]:
    """Lessons first, then concepts that have no lesson yet. Works offline on local data only."""
    q = words(query)[:8]
    if not q:
        return []
    cats = {c.leaf_key: c for c in repo.categories(db)}
    lessons = [x for x in load_all() if any(k in cats for k in x["leaves"])]
    hits = []
    for x in lessons:
        names = " ".join(cats[k].name + " " + (cats[k].group_name or "") for k in x["leaves"] if k in cats)
        s = _score(q, _fields(x) + [(4, names)])
        if s:
            k = next(k for k in x["leaves"] if k in cats)
            hits.append(
                {"leaf_key": k, "title": x["title"], "topic": cats[k].topic_name, "has_lesson": True, "score": s}
            )
    covered = leaf_keys_with_lessons()
    for k, c in cats.items():
        if k in covered:
            continue
        s = _score(q, [(3, c.name), (3, c.group_name or ""), (1, c.topic_name)])
        if s:
            hits.append({"leaf_key": k, "title": c.name, "topic": c.topic_name, "has_lesson": False, "score": s})
    hits.sort(key=lambda h: (-h["has_lesson"], -h["score"], h["title"]))
    return hits[:limit]


def describe(db: Session, key: str) -> dict | None:
    """The lesson for a leaf with names resolved for its prerequisites and related concepts; None if the leaf is unknown."""
    cats = {c.leaf_key: c for c in repo.categories(db)}
    c = cats.get(key)
    if c is None:
        return None

    def ref(k: str) -> dict | None:
        o = cats.get(k)
        return (
            None
            if o is None
            else {
                "leaf_key": k,
                "name": o.name,
                "group": o.group_name,
                "topic": o.topic_name,
                "has_lesson": for_leaf(k) is not None,
            }
        )

    lesson = for_leaf(key)
    out = {"leaf": ref(key), "lesson": None}
    if lesson:
        body = {s: lesson[s] for s in SECTIONS if s in lesson}
        out["lesson"] = {
            "id": lesson["id"],
            "title": lesson["title"],
            "status": lesson["status"],
            **body,
            "covers": [r for r in map(ref, lesson["leaves"]) if r],
            "prerequisites": [r for r in map(ref, lesson.get("prerequisites", [])) if r],
            "related": [r for r in map(ref, lesson.get("related", [])) if r],
        }
    return out
