"""create tables tags

Revision ID: 21f3e12b5fc0
Revises: 72a5c989046b
Create Date: 2026-01-26 18:25:47.176915

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "21f3e12b5fc0"
down_revision: Union[str, Sequence[str], None] = "72a5c989046b"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "tags",
        sa.Column("name", sa.Text(), nullable=False),
        sa.CheckConstraint(
            "length(name) <= 100",
            name=op.f("ck_tags_name_length"),
        ),
        sa.PrimaryKeyConstraint("name", name=op.f("pk_tags")),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("tags")
