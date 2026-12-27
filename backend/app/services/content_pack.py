"""Content packs: one JSON document that describes an examination's structure (subjects, topics, concepts, prerequisites).

`validate` reports every problem without touching the database. `install` adds or updates structure by stable key and never
touches attempts, statistics, sessions, mastery or settings of the student. Questions are loaded separately (services/seed).
Pack format (schema_version 1):
  manifest: {pack_id, examination_key, version, schema_version}
  examination: {name, description?, exam_type?, is_active?, sort_order?, settings?}
  subjects: [{code, name, description?, leaves: [{key, topic_code, topic_name, group?, name}]}]
  prerequisites: [{concept: <leaf key>, requires: <leaf key>}]
Rules: subject codes and leaf keys are stable identifiers and are unique across all examinations, so another examination's
keys must be namespaced (for example "jlss:M1/Algebra").
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import ConceptPrerequisite, Examination, QuestionCategory, Subject

SCHEMA_VERSION = 1


class PackError(Exception):
    def __init__(self, problems: list[str]):
        super().__init__("; ".join(problems))
        self.problems = problems


def _cycle(edges: set[tuple[str, str]]) -> list[str] | None:
    """Return a cycle among (concept, requires) edges, or None."""
    graph: dict[str, list[str]] = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
    state: dict[str, int] = {}

    def visit(n: str, path: list[str]) -> list[str] | None:
        state[n] = 1
        for m in graph.get(n, []):
            if state.get(m) == 1:
                return path + [n, m]
            if state.get(m) is None and (c := visit(m, path + [n])):
                return c
        state[n] = 2
        return None

    for n in list(graph):
        if state.get(n) is None and (c := visit(n, [])):
            return c
    return None


def validate(pack: dict, db: Session | None = None, subjects: list[dict] | None = None) -> list[str]:
    """`subjects` lets the caller supply the subject list when it is stored beside the pack (the CSC syllabus file)."""
    errs: list[str] = []
    man = pack.get("manifest") or {}
    for f in ("pack_id", "examination_key", "version"):
        if not str(man.get(f) or "").strip():
            errs.append(f"manifest.{f} is required")
    if man.get("schema_version") != SCHEMA_VERSION:
        errs.append(f"manifest.schema_version must be {SCHEMA_VERSION}")
    exam = pack.get("examination") or {}
    if not str(exam.get("name") or "").strip():
        errs.append("examination.name is required")
    subs = subjects if subjects is not None else pack.get("subjects") or []
    if not subs:
        errs.append("a pack needs at least one subject")
    codes: set[str] = set()
    keys: set[str] = set()
    for s in subs:
        code = str(s.get("code") or "")
        if not code or len(code) > 4:
            errs.append(f"subject code {code!r} must be 1 to 4 characters")
        if code in codes:
            errs.append(f"duplicate subject code {code!r}")
        codes.add(code)
        if not str(s.get("name") or "").strip():
            errs.append(f"subject {code!r} has no name")
        for leaf in s.get("leaves") or []:
            k = leaf.get("key")
            miss = [f for f in ("key", "topic_code", "topic_name", "name") if not str(leaf.get(f) or "").strip()]
            if miss:
                errs.append(f"leaf {k!r} in subject {code!r} is missing {', '.join(miss)}")
            if k in keys:
                errs.append(f"duplicate leaf key {k!r}")
            keys.add(k)
    mock = (exam.get("settings") or {}).get("mock")
    if mock:
        dist = mock.get("distribution") or {}
        if sum(dist.values()) != mock.get("items"):
            errs.append(f"mock distribution adds up to {sum(dist.values())}, not items={mock.get('items')}")
        if set(dist) - codes:
            errs.append(f"mock distribution names unknown subjects: {sorted(set(dist) - codes)}")
        if not isinstance(mock.get("minutes"), int) or mock["minutes"] <= 0:
            errs.append("mock.minutes must be a positive integer")
    known = set(keys)
    owner_keys: dict[str, str] = {}
    if db is not None:
        for key, ekey in db.execute(
            select(QuestionCategory.leaf_key, Examination.key)
            .join(Subject, QuestionCategory.subject_id == Subject.id)
            .join(Examination, Subject.examination_id == Examination.id)
        ):
            owner_keys[key] = ekey
        known |= set(owner_keys)
        for code, ekey in db.execute(
            select(Subject.code, Examination.key).join(Examination, Subject.examination_id == Examination.id)
        ):
            if code in codes and ekey != man.get("examination_key"):
                errs.append(f"subject code {code!r} already belongs to examination {ekey!r}")
        for k in keys:
            if owner_keys.get(k, man.get("examination_key")) != man.get("examination_key"):
                errs.append(f"leaf key {k!r} already belongs to examination {owner_keys[k]!r}")
    edges: set[tuple[str, str]] = set()
    for p in pack.get("prerequisites") or []:
        a, b = p.get("concept"), p.get("requires")
        if a not in known or b not in known:
            errs.append(f"prerequisite {a!r} -> {b!r} names an unknown concept")
        elif a == b:
            errs.append(f"concept {a!r} cannot require itself")
        else:
            edges.add((a, b))
    if db is not None:
        by_id = {c.id: c.leaf_key for c in db.scalars(select(QuestionCategory))}
        edges |= {(by_id[r.concept_id], by_id[r.prerequisite_id]) for r in db.scalars(select(ConceptPrerequisite))}
    if cyc := _cycle(edges):
        errs.append("prerequisite cycle: " + " -> ".join(cyc))
    return errs


def install(db: Session, pack: dict, subjects: list[dict] | None = None) -> dict:
    """Add or update structure. Existing subjects and leaves are kept as they are (students may have renamed nothing, but we never overwrite)."""
    problems = validate(pack, db, subjects)
    if problems:
        raise PackError(problems)
    man, info = pack["manifest"], pack["examination"]
    added = {"subjects": 0, "categories": 0, "prerequisites": 0}
    exam = db.scalar(select(Examination).where(Examination.key == man["examination_key"]))
    if exam is None:
        exam = Examination(key=man["examination_key"], name=info["name"])
        db.add(exam)
    exam.name = info["name"]
    exam.description = info.get("description", exam.description or "")
    exam.exam_type = info.get("exam_type", exam.exam_type or "certification")
    exam.is_active = bool(info.get("is_active", True))
    exam.sort_order = int(info.get("sort_order", 0))
    exam.settings_json = info.get("settings")
    exam.content_version = str(man["version"])
    db.flush()
    subs = {s.code: s for s in db.scalars(select(Subject))}
    cats = {c.leaf_key: c for c in db.scalars(select(QuestionCategory))}
    for s in subjects if subjects is not None else pack["subjects"]:
        subj = subs.get(s["code"])
        if subj is None:
            subj = Subject(code=s["code"], name=s["name"], description=s.get("description", ""), examination_id=exam.id)
            db.add(subj)
            db.flush()
            subs[s["code"]] = subj
            added["subjects"] += 1
        elif subj.examination_id is None:
            subj.examination_id = exam.id
        for leaf in s.get("leaves") or []:
            if leaf["key"] not in cats:
                c = QuestionCategory(
                    subject_id=subj.id,
                    topic_code=leaf["topic_code"],
                    topic_name=leaf["topic_name"],
                    group_name=leaf.get("group"),
                    name=leaf["name"],
                    leaf_key=leaf["key"],
                )
                db.add(c)
                cats[leaf["key"]] = c
                added["categories"] += 1
    db.flush()
    have = {(r.concept_id, r.prerequisite_id) for r in db.scalars(select(ConceptPrerequisite))}
    for p in pack.get("prerequisites") or []:
        pair = (cats[p["concept"]].id, cats[p["requires"]].id)
        if pair not in have:
            db.add(ConceptPrerequisite(concept_id=pair[0], prerequisite_id=pair[1]))
            have.add(pair)
            added["prerequisites"] += 1
    db.flush()
    return added


def prerequisites_of(db: Session, leaf_key: str) -> list[str]:
    """Leaf keys that should be understood before `leaf_key`."""
    cat = db.scalar(select(QuestionCategory).where(QuestionCategory.leaf_key == leaf_key))
    if cat is None:
        return []
    return list(
        db.scalars(
            select(QuestionCategory.leaf_key)
            .join(ConceptPrerequisite, ConceptPrerequisite.prerequisite_id == QuestionCategory.id)
            .where(ConceptPrerequisite.concept_id == cat.id)
            .order_by(QuestionCategory.id)
        )
    )
