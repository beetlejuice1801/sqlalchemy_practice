"""add created_at to tag tables

Revision ID: f634107c1e56
Revises: d790b810bc06
Create Date: 2026-01-27 16:50:58.537596

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "f634107c1e56"
down_revision: Union[str, Sequence[str], None] = "d790b810bc06"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "tags",
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.text("now()"),
            nullable=False,
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("tags", "created_at")
