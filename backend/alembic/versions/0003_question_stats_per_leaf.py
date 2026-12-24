"""question_stats unique per (category_id, content_hash)

The same question content can be generated under several leaves (audit finding F1).
The old unnamed UNIQUE(content_hash) made them share one row. The table is rebuilt
(SQLite cannot drop an unnamed constraint) and every existing row is kept.

Revision ID: 0003
Revises: 0002
"""
from alembic import op
import sqlalchemy as sa


revision = '0003'
down_revision = '0002'
branch_labels = None
depends_on = None

COLUMNS = ("id, content_hash, category_id, attempts, correct, ever_wrong, last_ok, streak, "
           "last_at, due_at, first_ok, difficulty, days_json")


def _create(name: str, per_leaf: bool) -> None:
    constraint = (sa.UniqueConstraint('category_id', 'content_hash', name='uq_question_stats_leaf_hash')
                  if per_leaf else sa.UniqueConstraint('content_hash'))
    op.create_table(
        name,
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('content_hash', sa.String(length=40), nullable=False),
        sa.Column('category_id', sa.Integer(), nullable=False),
        sa.Column('attempts', sa.Integer(), nullable=False),
        sa.Column('correct', sa.Integer(), nullable=False),
        sa.Column('ever_wrong', sa.Boolean(), nullable=False),
        sa.Column('last_ok', sa.Boolean(), nullable=False),
        sa.Column('streak', sa.Integer(), nullable=False),
        sa.Column('last_at', sa.DateTime(), nullable=True),
        sa.Column('due_at', sa.DateTime(), nullable=True),
        sa.Column('first_ok', sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column('difficulty', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('days_json', sa.JSON(), nullable=True),
        sa.ForeignKeyConstraint(['category_id'], ['question_categories.id']),
        sa.PrimaryKeyConstraint('id'),
        constraint,
    )


def _rebuild(per_leaf: bool) -> None:
    _create('question_stats_new', per_leaf)
    op.execute(f"INSERT INTO question_stats_new ({COLUMNS}) SELECT {COLUMNS} FROM question_stats")
    op.drop_table('question_stats')  # also drops its indexes
    op.rename_table('question_stats_new', 'question_stats')
    op.create_index('ix_question_stats_category_id', 'question_stats', ['category_id'], unique=False)
    op.create_index('ix_question_stats_due_at', 'question_stats', ['due_at'], unique=False)


def upgrade() -> None:
    _rebuild(per_leaf=True)


def downgrade() -> None:
    # Only possible while no hash has rows under two leaves; keep the most recently used row per hash.
    op.execute("DELETE FROM question_stats WHERE id NOT IN (SELECT MAX(id) FROM question_stats GROUP BY content_hash)")
    _rebuild(per_leaf=False)
