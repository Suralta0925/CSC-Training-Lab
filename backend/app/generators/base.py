"""Common question type and generator interface used by every subject."""

import hashlib
import json
import random
from dataclasses import dataclass, field
from typing import Protocol

# Extra keys that only add to feedback; they never change a question's identity (history is keyed by the hash).
FEEDBACK_ONLY = {"corrected"}


@dataclass
class QuestionDraft:
    leaf_key: str
    difficulty: int  # 1 easy .. 3 hard
    stem: str
    options: list[str]
    answer: int  # index of the correct option
    explanations: list[str]  # one per option
    passage: str | None = None
    extra: dict = field(default_factory=dict)  # figures, tables, charts (JSON-serialisable)
    concept: str | None = None
    tip: str | None = None
    source: str = "generated"  # "generated" or "curated"
    seed: int | None = None
    fixed_order: bool = False  # True/False items keep their option order

    def content_hash(self) -> str:
        extra = {k: v for k, v in self.extra.items() if v and k not in FEEDBACK_ONLY}
        raw = json.dumps([self.stem, self.passage, sorted(self.options), extra], sort_keys=True, ensure_ascii=False)
        return hashlib.sha1(raw.encode()).hexdigest()

    def shuffled(self, rng: random.Random) -> "QuestionDraft":
        """Randomise answer positions (explanations move with their options)."""
        if self.fixed_order:
            return self
        order = list(range(len(self.options)))
        rng.shuffle(order)
        return QuestionDraft(
            **{
                **self.__dict__,
                "options": [self.options[i] for i in order],
                "explanations": [self.explanations[i] for i in order],
                "answer": order.index(self.answer),
            }
        )

    def to_snapshot(self) -> dict:
        return {
            "leaf": self.leaf_key,
            "difficulty": self.difficulty,
            "stem": self.stem,
            "options": self.options,
            "answer": self.answer,
            "explanations": self.explanations,
            "passage": self.passage,
            "extra": self.extra,
            "concept": self.concept,
            "tip": self.tip,
            "source": self.source,
            "seed": self.seed,
        }


class Generator(Protocol):
    """Every generator exposes the same interface so the exam engine never needs to know the internals."""

    leaf_keys: list[str]

    def generate(self, leaf_key: str, difficulty: int, rng: random.Random) -> QuestionDraft: ...


class GenerationError(Exception):
    pass
