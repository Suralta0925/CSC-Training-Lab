"""Chooses questions for a session: generators first where they exist, curated bank otherwise.
Invalid generator output is rejected and regenerated; failures never reach the learner."""

import logging
import random
from datetime import datetime
from typing import Any

from sqlalchemy.orm import Session

from app.generators import registry
from app.generators.base import GenerationError, QuestionDraft
from app.models import Question
from app.repositories import exam as repo
from app.validators.question import validate

log = logging.getLogger(__name__)
MAX_ATTEMPTS = 25


def to_draft(q: Question, leaf_key: str) -> QuestionDraft:
    return QuestionDraft(
        leaf_key=leaf_key,
        difficulty=q.difficulty,
        stem=q.stem,
        passage=q.passage,
        options=[o.text for o in q.options],
        answer=next(o.position for o in q.options if o.is_correct),
        explanations=[o.explanation for o in q.options],
        extra=q.extra_json or {},
        concept=q.concept,
        tip=q.tip,
        source=q.source,
    )


def draw(
    db: Session, category, difficulty: int | None, rng: random.Random, seen: set[str], now: datetime | None = None
) -> QuestionDraft | None:
    now = now or datetime.now()
    key = category.leaf_key
    gen = registry.get(key)
    curated = repo.curated_for(db, category.id)
    if difficulty:
        same = [q for q in curated if q.difficulty == difficulty]
        curated_pool = same or curated
    else:
        curated_pool = curated
    use_gen = gen is not None and (not curated_pool or rng.random() < 0.7)
    if use_gen:
        assert gen is not None
        for _ in range(MAX_ATTEMPTS):
            d = difficulty or rng.choice((1, 2, 3))
            seed = rng.getrandbits(31)
            try:
                draft = gen.generate(key, d, random.Random(seed))
            except GenerationError as e:
                log.warning("generator failed for %s: %s", key, e)
                continue
            draft.seed = seed
            problems = validate(draft, seen_hashes=seen)
            if problems:
                log.warning("rejected generated question for %s: %s", key, problems)
                continue
            return draft.shuffled(rng)
        log.error("generator for %s produced no valid question; falling back to curated bank", key)
    candidates = [q for q in curated_pool if _hash(q, key) not in seen]
    if not candidates:
        return None
    stats = repo.stats_for(db, category.id)
    weights = []
    for q in candidates:
        s = stats.get(_hash(q, key))
        weights.append(3.0 if s and s.ever_wrong and s.due_at and s.due_at <= now else 2.0 if s is None else 1.0)
    q = rng.choices(candidates, weights)[0]
    return to_draft(q, key).shuffled(rng)


def _hash(q: Question, key: str) -> str:
    return q.content_hash


def spread(
    db: Session, categories: list, count: int, difficulty: int | None, rng: random.Random, seen: set[str]
) -> list[tuple[object, QuestionDraft]]:
    """Even spread across topics, then random leaf within the topic; leaves that run dry are dropped."""
    by_topic: dict[str, list] = {}
    for c in categories:
        by_topic.setdefault(c.topic_code, []).append(c)
    out: list[Any] = []
    order = list(by_topic)
    rng.shuffle(order)
    while len(out) < count and by_topic:
        for t in list(order):
            if len(out) >= count:
                break
            leaves = by_topic.get(t)
            if not leaves:
                order.remove(t)
                by_topic.pop(t, None)
                continue
            leaf = rng.choice(leaves)
            d = draw(db, leaf, difficulty, rng, seen)
            if d is None:
                leaves.remove(leaf)
                continue
            seen.add(d.content_hash())
            out.append((leaf, d))
        if all(not v for v in by_topic.values()):
            break
    return out
