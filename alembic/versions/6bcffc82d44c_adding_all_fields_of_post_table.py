"""adding all fields of Post table

Revision ID: 6bcffc82d44c
Revises: d765d8c6a0c4
Create Date: 2026-06-30 15:15:01.084279

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6bcffc82d44c'
down_revision: Union[str, Sequence[str], None] = 'd765d8c6a0c4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "Posts",
        sa.Column(
            "published",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("true")
        )
    )

    op.add_column(
        "Posts",
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=True),
            nullable=False,
            server_default=sa.text("now()")
        )
    )


    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("Posts","published")
    op.drop_column("Posts","created_at")
    pass
