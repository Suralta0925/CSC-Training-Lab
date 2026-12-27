"""examinations, subject-to-examination link, concept prerequisites

Adds the smallest structure needed to hold more than one examination and a concept graph.
Existing rows are kept: every current subject is linked to the CSC Professional examination.

Revision ID: 0004
Revises: 0003
"""
import json

from alembic import op
import sqlalchemy as sa


revision = '0004'
down_revision = '0003'
branch_labels = None
depends_on = None

CSC_SETTINGS = {"mock": {"items": 150, "minutes": 190, "distribution": {"A": 45, "B": 40, "C": 45, "D": 20}}}


def upgrade() -> None:
    exams = op.create_table(
        'examinations',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('key', sa.String(length=64), nullable=False, unique=True),
        sa.Column('name', sa.String(length=200), nullable=False),
        sa.Column('description', sa.Text(), nullable=False, server_default=''),
        sa.Column('exam_type', sa.String(length=40), nullable=False, server_default='certification'),
        sa.Column('content_version', sa.String(length=32), nullable=False, server_default='0'),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column('sort_order', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('settings_json', sa.JSON(), nullable=True),
    )
    op.bulk_insert(exams, [{
        'id': 1, 'key': 'csc_professional', 'name': 'Civil Service Examination (Professional)',
        'description': 'Career Service Examination, Professional level.', 'exam_type': 'certification',
        'content_version': '0', 'is_active': True, 'sort_order': 0, 'settings_json': json.dumps(CSC_SETTINGS)}])
    # Plain ADD COLUMN: SQLite keeps the table (and every foreign key that points at it) in place.
    op.execute("ALTER TABLE subjects ADD COLUMN examination_id INTEGER REFERENCES examinations(id)")
    op.execute("UPDATE subjects SET examination_id = 1")
    op.create_index('ix_subjects_examination_id', 'subjects', ['examination_id'])
    op.create_table(
        'concept_prerequisites',
        sa.Column('concept_id', sa.Integer(), sa.ForeignKey('question_categories.id'), primary_key=True),
        sa.Column('prerequisite_id', sa.Integer(), sa.ForeignKey('question_categories.id'), primary_key=True),
        sa.CheckConstraint('concept_id != prerequisite_id', name='ck_prereq_not_self'),
    )
    op.create_index('ix_concept_prereq_prerequisite', 'concept_prerequisites', ['prerequisite_id'])


def downgrade() -> None:
    op.drop_table('concept_prerequisites')
    # SQLite cannot drop a column that carries a foreign key without rebuilding the referenced table, so the
    # nullable column stays (unused) after a downgrade; its values are cleared so the examinations table can go.
    op.execute("UPDATE subjects SET examination_id = NULL")
    op.drop_index('ix_subjects_examination_id', table_name='subjects')
    op.drop_table('examinations')
