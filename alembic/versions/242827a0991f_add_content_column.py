"""add content column

Revision ID: 242827a0991f
Revises: 2c1f2a73f8f1
Create Date: 2026-06-30 10:15:45.482500

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '242827a0991f'
down_revision: Union[str, Sequence[str], None] = '2c1f2a73f8f1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('Posts',sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('Posts','content')
    pass
