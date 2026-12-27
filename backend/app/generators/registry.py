"""Maps category keys to generators. Categories without one are served from the curated bank."""

from app.generators.base import Generator

_REG: dict[str, Generator] = {}


def register(gen: Generator) -> None:
    for k in gen.leaf_keys:
        _REG[k] = gen


def get(leaf_key: str) -> Generator | None:
    return _REG.get(leaf_key)


def registered() -> list[str]:
    return sorted(_REG)


def clear() -> None:  # tests
    _REG.clear()
