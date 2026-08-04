"""add document chunks

Revision ID: 2a12ece519c5
Revises: 929580e85a38
Create Date: 2026-08-04 10:13:16.868556

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2a12ece519c5'
down_revision: Union[str, Sequence[str], None] = '929580e85a38'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_table(
        'document_chunks',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('document_id', sa.Integer(), nullable=False),
        sa.Column('chunk_index', sa.Integer(), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.ForeignKeyConstraint(
            ['document_id'],
            ['documents.id'],
        ),
        sa.PrimaryKeyConstraint('id')
    )

    op.create_index(
        op.f('ix_document_chunks_document_id'),
        'document_chunks',
        ['document_id'],
        unique=False,
    )

    op.create_index(
        op.f('ix_document_chunks_id'),
        'document_chunks',
        ['id'],
        unique=False,
    )

def downgrade() -> None:
    """Downgrade schema."""

    op.drop_index(
        op.f('ix_document_chunks_id'),
        table_name='document_chunks'
    )

    op.drop_index(
        op.f('ix_document_chunks_document_id'),
        table_name='document_chunks'
    )

    op.drop_table('document_chunks')