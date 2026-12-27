"""Shared scaffolding for table-driven Verbal generators (A1, A5, A6 and friends).

A generator here is a function (rng, difficulty) -> QuestionDraft. Data lives in the *_data modules; wrong options are
sampled from other rows, and tests check that no wrong option is acceptable.
"""

import random
from collections.abc import Callable

from app.generators.base import GenerationError
from app.generators.numerical.helpers import mk

TABLE: dict[str, list[Callable]] = {}


def leaf(key: str):
    """Register a function for a leaf key such as 'A1/Idiomatic expressions'."""

    def deco(fn):
        TABLE.setdefault(key, []).append(fn)
        return fn

    return deco


def mcq(
    key: str,
    d: int,
    stem: str,
    correct: str,
    pool,
    r: random.Random,
    why_ok: str,
    why_bad,
    *,
    passage: str | None = None,
    concept: str = "",
    tip: str = "",
    n: int = 3,
    extra: dict | None = None,
):
    """Multiple choice with the correct option plus n wrong ones sampled from pool (a list of strings)."""
    wr = [w for w in dict.fromkeys(pool) if w != correct]
    if len(wr) < n:
        raise GenerationError(f"{key}: only {len(wr)} distractors")
    wr = r.sample(wr, n)
    q = mk(
        key,
        d,
        stem,
        correct,
        [(w, why_bad(w) if callable(why_bad) else why_bad) for w in wr],
        why_ok,
        concept=concept,
        tip=tip,
        show=str,
    )
    if passage:
        q.passage = passage
    if extra:
        q.extra = extra
    return q


class TableGenerator:
    leaf_keys: list[str] = []

    def __init__(self, prefixes: tuple[str, ...] = ()):
        self.leaf_keys = sorted(k for k in TABLE if not prefixes or k.startswith(prefixes))

    def generate(self, leaf_key: str, difficulty: int, rng: random.Random):
        fns = TABLE[leaf_key]
        fn = fns[rng.randrange(len(fns))]
        return fn(rng, difficulty, leaf_key)
