from app.generators import registry

from . import arithmetic, sequences, word_problems  # noqa: F401  (registers the families)
from .helpers import FAMILIES, FamilyGenerator


def register_all() -> None:
    registry.register(FamilyGenerator())


__all__ = ["register_all", "FAMILIES"]
