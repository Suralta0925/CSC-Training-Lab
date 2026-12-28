# Documentation index

Each fact has one owner file. Other files link to the owner instead of copying the fact, so only one place needs updating.

| Fact | Owner |
|---|---|
| What is done, what is next, known bugs, last test results | [PROJECT_STATUS.md](PROJECT_STATUS.md) |
| Roadmap and phase order | [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) |
| Why a decision was made | [DECISIONS.md](DECISIONS.md) |
| How the system is built today (routes, tables, pipeline) | [ARCHITECTURE.md](ARCHITECTURE.md) |
| How it should evolve (requirements, trade-offs, Phases 2 to 6) | [SYSTEM-DESIGN.md](SYSTEM-DESIGN.md) |
| Open technical debt and its score | [TECH-DEBT.md](TECH-DEBT.md) |
| Open tasks | [TODO.md](TODO.md) |
| What changed and when | [CHANGELOG.md](CHANGELOG.md), [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md) |
| Generator coverage per category | [LEAF-INVENTORY.md](LEAF-INVENTORY.md) (rewritten by `scripts/audit_leaves.py`), [LEAF-GENERATOR-AUDIT.md](LEAF-GENERATOR-AUDIT.md) |
| Where content came from, licences | [CONTENT-SOURCES.md](CONTENT-SOURCES.md), [LICENSES.md](LICENSES.md) |
| Artifact feature parity | [STATUS.md](STATUS.md) |
| Updating an installed copy | [UPDATING.md](UPDATING.md) |
| Hand-off notes for a new session | [SESSION-HANDOFF.md](SESSION-HANDOFF.md) |

Checks that stop drift: `backend/tests/test_docs.py` fails when an API route is missing from ARCHITECTURE.md, when the migration list is out of date, or when a relative link in these files points nowhere.
