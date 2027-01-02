"""Row and pool shapes for the fact tables."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Row:
    leaf: str
    answer: str
    clue: str


@dataclass(frozen=True)
class TermPool:
    name: str
    noun: str  # "Republic Act", "agency", "term" ...
    rows: tuple[Row, ...]
    concept: str
    tip: str


@dataclass(frozen=True)
class Item:
    leaf: str
    item: str  # with article, e.g. "a banana peel"
    cls: str
    why: str


@dataclass(frozen=True)
class ClassPool:
    name: str
    classes: dict[str, str]  # class name -> phrase used after "is", e.g. "a renewable resource"
    items: tuple[Item, ...]
    item_stem: str  # with {item}
    class_stem: str  # with {phrase}
    concept: str
    tip: str
