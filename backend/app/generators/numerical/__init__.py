from app.generators import registry

from . import arithmetic, number_systems, sequences, word_problems  # noqa: F401  (registers the families)
from .helpers import FAMILIES, FamilyGenerator


def register_all() -> None:
    gen = FamilyGenerator()
    gen.leaf_keys = [k for k in gen.leaf_keys if k.startswith("B")]   # FAMILIES is shared with other subjects
    registry.register(gen)


__all__ = ["register_all", "FAMILIES"]
