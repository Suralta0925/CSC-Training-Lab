from app.generators import registry
from app.generators.numerical.helpers import FAMILIES, FamilyGenerator

from . import analogies, data_interp, figures, inference, logic, patterns, reasoning  # noqa: F401  (registers the families)

PREFIXES = ("C6/", "C2/", "C3/", "C1/", "C5/", "C4/")


def register_all() -> None:
    gen = FamilyGenerator()
    gen.leaf_keys = sorted(k for k in FAMILIES if k.startswith(PREFIXES))
    registry.register(gen)
