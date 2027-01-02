"""etymology sources and entries

Adds two content tables for word-origin notes. Nothing existing is touched. An entry can only be 'verified' when it has a
reference and evidence of the check (who, when, how, what was compared); a URL alone does not qualify.

Revision ID: 0005
Revises: 0004
"""
from alembic import op
import sqlalchemy as sa


revision = '0005'
down_revision = '0004'
branch_labels = None
depends_on = None

VERIFIED_CHECK = (
    "verification_status <> 'verified' OR ("
    "source_id IS NOT NULL AND source_ref <> '' AND verified_by IS NOT NULL AND verified_by <> '' "
    "AND verified_at IS NOT NULL AND verification_method IS NOT NULL AND verification_note <> '')"
)


def upgrade() -> None:
    op.create_table(
        'etymology_sources',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('key', sa.String(length=64), nullable=False, unique=True),
        sa.Column('name', sa.String(length=200), nullable=False),
        sa.Column('kind', sa.String(length=20), nullable=False),
        sa.Column('license', sa.String(length=100), nullable=False, server_default=''),
        sa.Column('attribution_text', sa.Text(), nullable=False, server_default=''),
        sa.Column('url', sa.String(length=500), nullable=False, server_default=''),
        sa.Column('retrieved_at', sa.DateTime(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=False, server_default=''),
        sa.CheckConstraint("kind IN ('authored', 'reference', 'wiktionary', 'owner')", name='ck_etymology_source_kind'),
    )
    op.create_table(
        'etymology_entries',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('lemma_norm', sa.String(length=80), nullable=False),
        sa.Column('lemma', sa.String(length=80), nullable=False),
        sa.Column('pos', sa.String(length=1), nullable=False, server_default=''),
        sa.Column('sense_key', sa.String(length=80), nullable=False, server_default=''),
        sa.Column('sense_gloss', sa.Text(), nullable=False, server_default=''),
        sa.Column('origin_language', sa.String(length=80), nullable=False),
        sa.Column('root_word', sa.String(length=120), nullable=False, server_default=''),
        sa.Column('root_meaning', sa.Text(), nullable=False, server_default=''),
        sa.Column('development', sa.Text(), nullable=False, server_default=''),
        sa.Column('verification_status', sa.String(length=12), nullable=False, server_default='unverified'),
        sa.Column('verification_method', sa.String(length=24), nullable=True),
        sa.Column('verified_by', sa.String(length=80), nullable=True),
        sa.Column('verified_at', sa.DateTime(), nullable=True),
        sa.Column('verification_note', sa.Text(), nullable=False, server_default=''),
        sa.Column('source_id', sa.Integer(), sa.ForeignKey('etymology_sources.id'), nullable=True),
        sa.Column('source_ref', sa.String(length=500), nullable=False, server_default=''),
        sa.Column('revision', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.CheckConstraint("verification_status IN ('unverified', 'verified', 'disputed')", name='ck_etymology_status'),
        sa.CheckConstraint(
            "verification_method IS NULL OR verification_method IN ('owner_review', 'reference_checked', 'two_references')",
            name='ck_etymology_method',
        ),
        sa.CheckConstraint("origin_language <> ''", name='ck_etymology_language'),
        sa.CheckConstraint(VERIFIED_CHECK, name='ck_etymology_verified_needs_evidence'),
    )
    op.create_index('uq_etymology_word_sense', 'etymology_entries', ['lemma_norm', 'pos', 'sense_key'], unique=True)


def downgrade() -> None:
    op.drop_index('uq_etymology_word_sense', table_name='etymology_entries')
    op.drop_table('etymology_entries')
    op.drop_table('etymology_sources')
