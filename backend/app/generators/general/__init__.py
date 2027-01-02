"""General Information (subject D) generators: questions built from small fact tables instead of written one by one."""

from app.generators import registry

from .facts import FactGenerator


def register_all() -> None:
    registry.register(FactGenerator())


__all__ = ["register_all", "FactGenerator"]
