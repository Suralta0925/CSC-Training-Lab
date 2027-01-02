"""Fact-table generator for General Information leaves.

Two table shapes:
* TermPool: rows of (leaf, answer, clue). The clue is a predicate that follows the answer ("is the Philippine Clean Air Act").
  Forward: "Which {noun} {clue}?" with answers of other rows as options.
  Reverse: "Which description fits {answer}?" with clues of other rows as options.
* ClassPool: rows of (leaf, item, class, why). Item to class ("a banana peel" is biodegradable waste) and class to item.

Every wrong option is explained with its own row, so the explanation is always about what that option really is.
Data lives in the facts_* modules; tests check shape, leaf keys and that no two rows of a pool share a clue.
"""

import random

from app.generators.base import GenerationError, QuestionDraft
from app.generators.numerical.helpers import mk

from . import facts_d1, facts_d2, facts_d3, facts_d4
from .model import ClassPool, Item, Row, TermPool

TERM_POOLS = facts_d1.TERM_POOLS + facts_d2.TERM_POOLS + facts_d3.TERM_POOLS + facts_d4.TERM_POOLS
CLASS_POOLS = facts_d1.CLASS_POOLS + facts_d2.CLASS_POOLS + facts_d3.CLASS_POOLS + facts_d4.CLASS_POOLS


def up(s: str) -> str:
    return s[0].upper() + s[1:]


def _term(pool: TermPool, row: Row, d: int, rng: random.Random) -> QuestionDraft:
    others = [r for r in pool.rows if r.answer != row.answer]
    if len({r.answer for r in others}) < 3:
        raise GenerationError(f"{pool.name}: not enough distinct answers")
    reverse = d >= 2 and rng.random() < 0.6
    picked: list[Row] = []
    for r in rng.sample(others, len(others)):
        if all(r.answer != p.answer and r.clue != p.clue for p in picked):
            picked.append(r)
        if len(picked) == 3:
            break
    if len(picked) < 3:
        raise GenerationError(f"{pool.name}: could not pick distractors")
    if reverse:
        q = mk(
            row.leaf,
            d,
            f"Which description fits {row.answer}?",
            f"It {row.clue}",
            [(f"It {r.clue}", f"That describes {r.answer}, not {row.answer}.") for r in picked],
            f"{row.answer} {row.clue}.",
            concept=pool.concept,
            tip=pool.tip,
            show=str,
        )
    else:
        q = mk(
            row.leaf,
            d,
            f"Which {pool.noun} {row.clue}?",
            row.answer,
            [(r.answer, f"{r.answer} {r.clue}, so it does not match.") for r in picked],
            f"{row.answer} {row.clue}.",
            concept=pool.concept,
            tip=pool.tip,
            show=str,
        )
    q.seed = None
    return q


def _cls(pool: ClassPool, it: Item, d: int, rng: random.Random) -> QuestionDraft:
    phrase = pool.classes[it.cls]
    others = [c for c in pool.classes if c != it.cls]
    class_mode = len(pool.classes) < 4 or rng.random() < 0.5
    if not class_mode:
        # item -> class: the options are the class names
        wrongs = [(c, f"{up(it.item)} is not {pool.classes[c]}; it is {phrase}.") for c in rng.sample(others, 3)]
        return mk(
            it.leaf,
            d,
            pool.item_stem.format(item=it.item),
            it.cls,
            wrongs,
            f"{up(it.item)} is {phrase}: {it.why}",
            concept=pool.concept,
            tip=pool.tip,
            show=str,
        )
    # class -> item: this item, and items from other classes
    mine = it
    pool_others = [i for i in pool.items if i.cls != it.cls]
    if len(pool_others) < 3:
        raise GenerationError(f"{pool.name}: not enough items of other classes")
    picked: list[Item] = []
    for i in rng.sample(pool_others, len(pool_others)):
        if i.item != it.item and all(i.item != p.item for p in picked):
            picked.append(i)
        if len(picked) == 3:
            break
    if len(picked) < 3:
        raise GenerationError(f"{pool.name}: not enough distinct items")
    return mk(
        mine.leaf,
        d,
        pool.class_stem.format(phrase=phrase),
        up(mine.item),
        [(up(i.item), f"{up(i.item)} is {pool.classes[i.cls]}, not {phrase}.") for i in picked],
        f"{up(mine.item)} is {phrase}: {mine.why}",
        concept=pool.concept,
        tip=pool.tip,
        show=str,
    )


class FactGenerator:
    """Serves every leaf that has at least one row in a fact table."""

    def __init__(self) -> None:
        self._terms: dict[str, list[tuple[TermPool, Row]]] = {}
        self._items: dict[str, list[tuple[ClassPool, Item]]] = {}
        for tp in TERM_POOLS:
            for r in tp.rows:
                self._terms.setdefault(r.leaf, []).append((tp, r))
        for cp in CLASS_POOLS:
            for i in cp.items:
                self._items.setdefault(i.leaf, []).append((cp, i))
        self.leaf_keys = sorted(set(self._terms) | set(self._items))

    def generate(self, leaf_key: str, difficulty: int, rng: random.Random) -> QuestionDraft:
        choices: list[tuple[str, object, object]] = [("t", p, r) for p, r in self._terms.get(leaf_key, [])]
        choices += [("c", p, i) for p, i in self._items.get(leaf_key, [])]
        if not choices:
            raise GenerationError(f"no facts for {leaf_key}")
        kind, pool, row = choices[rng.randrange(len(choices))]
        if kind == "t":
            return _term(pool, row, difficulty, rng)  # type: ignore[arg-type]
        return _cls(pool, row, difficulty, rng)  # type: ignore[arg-type]
