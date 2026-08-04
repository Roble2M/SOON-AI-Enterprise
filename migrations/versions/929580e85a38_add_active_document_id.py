"""add active_document_id

Revision ID: 929580e85a38
Revises: 30c6660411c5
Create Date: 2026-08-03 18:28:29.128720

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "929580e85a38"
down_revision: Union[str, Sequence[str], None] = "30c6660411c5"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column(
        "chat_sessions",
        sa.Column(
            "active_document_id",
            sa.Integer(),
            nullable=True,
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_column(
        "chat_sessions",
        "active_document_id",
    )